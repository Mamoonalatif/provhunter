import argparse
from pathlib import Path

import numpy as np

from .detect import conformal_threshold, extract, fit_scorers
from .events import load, save
from .generate import dataset
from .graph import build
from .report import html, report, summarise

MAIN = "gnn x rarity (ProvHunter)"


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="provhunter")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("demo", help="write synthetic logs")
    p.add_argument("--out", type=Path, default=Path("data"))
    p = sub.add_parser("detect", help="train on benign logs, report on a new log")
    p.add_argument("--train", type=Path, required=True)
    p.add_argument("--calibrate", type=Path, required=True)
    p.add_argument("--log", type=Path, required=True)
    p.add_argument("--alpha", type=float, default=0.01)
    p.add_argument("--html", type=Path, default=Path("report.html"))
    p.add_argument("--ollama", metavar="MODEL")
    p = sub.add_parser("eval", help="run the experiments")
    p.add_argument("--seeds", type=int, default=10)
    args = parser.parse_args(argv)

    if args.command == "eval":
        from .evaluate import run

        print(run(Path("results"), args.seeds))
    elif args.command == "demo":
        args.out.mkdir(parents=True, exist_ok=True)
        for period, days in dataset(0).items():
            save([e for events, _ in days for e in events], args.out / f"{period}.jsonl")
        print(f"wrote train, calibrate, test and drift logs to {args.out}")
    else:
        for path in (args.train, args.calibrate, args.log):
            if not path.is_file():
                raise SystemExit(f"no log file at {path}; `provhunter demo` writes sample logs")

        def graphs(events):
            keys = sorted({(e.host, int(e.time)) for e in events})
            return [build([e for e in events if (e.host, int(e.time)) == k]) for k in keys]

        score = fit_scorers(graphs(load(args.train)), seed=0)[MAIN]
        threshold = conformal_threshold(
            np.concatenate([score(g) for g in graphs(load(args.calibrate))]), args.alpha)
        events = load(args.log)
        sections = []
        for g in graphs(events):
            picked = extract(g, score(g), threshold)
            if len(picked) > 1:
                sections.append(summarise(report(g, picked), events, args.ollama))
        args.html.write_text(html(sections or ["Nothing above the threshold."]), "utf-8")
        print(f"{len(sections)} host-days with findings; report written to {args.html}")


if __name__ == "__main__":
    main()

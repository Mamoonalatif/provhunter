import json
from pathlib import Path

import numpy as np
from sklearn.metrics import average_precision_score

from .detect import METHODS, conformal_threshold, extract, fit_scorers, neighbourhood
from .generate import dataset
from .graph import build

ALPHA = 0.01


def one_seed(seed: int, epochs: int = 30, stealth: bool = False) -> dict:
    data = dataset(seed, stealth)
    graphs = {p: [(build(events), bad) for events, bad in days] for p, days in data.items()}
    scorers = fit_scorers([g for g, _ in graphs["train"]], seed, epochs)
    out = {}
    for method in METHODS:
        score = scorers[method]
        calibration = np.concatenate([score(g) for g, _ in graphs["calibrate"]])
        threshold = conformal_threshold(calibration, ALPHA)
        row = {}
        for period in ("test", "drift"):
            scores = [score(g) for g, _ in graphs[period]]
            flat = np.concatenate(scores)
            truth = np.concatenate([[n in bad for n in g.nodes] for g, bad in graphs[period]])
            flagged = flat > threshold
            row |= {f"{period} auprc": float(average_precision_score(truth, flat)),
                    f"{period} false alarm rate": float(flagged[~truth].mean()),
                    f"{period} recall": float(flagged[truth].mean()),
                    f"{period} precision": float(truth[flagged].mean()) if flagged.any() else 0.0}
        for name, extractor in (("steiner", extract), ("neighbourhood", neighbourhood)):
            precision, recall, size = [], [], []
            for g, bad in graphs["test"]:
                if not bad:
                    continue
                picked = {g.nodes[i] for i in extractor(g, score(g), threshold)}
                precision.append(len(picked & bad) / len(picked) if picked else 0.0)
                recall.append(len(picked & bad) / len(bad))
                size.append(len(picked))
            row |= {f"{name} precision": float(np.mean(precision)), f"{name} recall": float(np.mean(recall)),
                    f"{name} nodes": float(np.mean(size))}
        out[method] = row
    return out


def markdown(runs: list[dict]) -> tuple[dict, str]:
    result = {m: {k: [float(np.mean([r[m][k] for r in runs])), float(np.std([r[m][k] for r in runs]))]
                  for k in runs[0][m]} for m in METHODS}

    def table(title, columns):
        lines = ["", title, "", "| method | " + " | ".join(c[0] for c in columns) + " |",
                 "|---" * (len(columns) + 1) + "|"]
        for m in METHODS:
            lines.append(f"| {m} | " + " | ".join(
                f"{result[m][k][0]:.3f} ± {result[m][k][1]:.3f}" for _, k in columns) + " |")
        return lines

    lines = [f"SYNTHETIC logs, {len(runs)} seeds. Target false-alarm rate per benign node: {ALPHA:.0%}."]
    for period, title in (("test", "Test period"), ("drift", "Drift period (new benign software)")):
        lines += table(f"## {title}", [("AUPRC", f"{period} auprc"),
                                       ("false alarm rate", f"{period} false alarm rate"),
                                       ("recall", f"{period} recall"), ("precision", f"{period} precision")])
    for name in ("steiner", "neighbourhood"):
        lines += table(f"## Attack subgraph: {name} (attacked host-days, test period)",
                       [("precision", f"{name} precision"), ("recall", f"{name} recall"),
                        ("nodes returned", f"{name} nodes")])
    return result, "\n".join(lines) + "\n"


def run(out: Path, seeds: int = 10) -> str:
    out.mkdir(parents=True, exist_ok=True)
    everything, parts = {}, []
    for label, stealth in (("Plain attacks", False), ("Disguised payload", True)):
        runs = []
        for seed in range(seeds):
            runs.append(one_seed(seed, stealth=stealth))
            print(label, "seed", seed, "done", flush=True)
        everything[label], text = markdown(runs)
        parts.append(f"# {label}\n\n{text}")
    (out / "results.json").write_text(json.dumps({"seeds": seeds, "results": everything}, indent=1), "utf-8")
    text = "\n".join(parts)
    (out / "results.md").write_text(text, "utf-8")
    return text

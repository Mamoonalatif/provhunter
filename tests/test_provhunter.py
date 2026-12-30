import numpy as np
import pytest

from provhunter import evaluate
from provhunter.cli import main
from provhunter.detect import METHODS, conformal_threshold, extract
from provhunter.events import Event, load, name_class, save
from provhunter.generate import dataset
from provhunter.graph import build
from provhunter.report import html, report, unknown_citations


def test_name_classes_generalise():
    first, second = "/home/ana/Documents/1.docx", "/home/chen/Documents/9.docx"
    assert name_class(first, "file") == name_class(second, "file")
    assert name_class("10.0.0.5:22", "socket") == "sock:internal:22"


def test_generator_is_reproducible_and_train_is_clean():
    data = dataset(3)
    assert data == dataset(3)
    assert not any(bad for p in ("train", "calibrate") for _, bad in data[p])
    assert sum(bool(bad) for _, bad in data["test"]) == 8


def test_log_roundtrip_and_bad_input(tmp_path):
    events = dataset(0)["train"][0][0]
    save(events, tmp_path / "a.jsonl")
    assert load(tmp_path / "a.jsonl") == events
    (tmp_path / "b.jsonl").write_text('{"id": "x"}\n')
    with pytest.raises(ValueError, match="line 1"):
        load(tmp_path / "b.jsonl")


def test_conformal_threshold_controls_false_alarms():
    rng = np.random.default_rng(0)
    rates = [float((rng.random(2000) > conformal_threshold(rng.random(500), 0.05)).mean())
             for _ in range(200)]
    assert np.mean(rates) == pytest.approx(0.05, abs=0.005)
    assert conformal_threshold(np.ones(5), 0.01) == float("inf")


def test_extraction_connects_flagged_nodes():
    def event(i, process, obj):
        return Event(f"h-d0-e{i}", i, "h", process, "/bin/x", "read", obj, obj, "file")

    g = build([event(0, "p", "a"), event(1, "p", "b"), event(2, "p", "c")])
    scores = np.array([0.0, 3.0, 3.0, 0.0])  # nodes: p, a, b, c
    assert extract(g, scores, 1.0) == [0, 1, 2]
    assert extract(g, np.zeros(4), 1.0) == []


def test_report_cites_real_events_and_escapes():
    events = dataset(0)["train"][0][0]
    g = build(events)
    text = report(g, list(range(len(g.nodes))))
    assert not unknown_citations(text, events)
    assert unknown_citations("see [h9-d0-e1]", events) == {"h9-d0-e1"}
    assert "<script>" not in html(["<script>"])


def test_one_seed_evaluation():
    out = evaluate.one_seed(0, epochs=2)
    assert set(out) == set(METHODS)
    assert 0 <= out["gnn"]["test auprc"] <= 1


def test_cli_demo_and_detect(tmp_path):
    main(["demo", "--out", str(tmp_path)])
    main(["detect", "--train", str(tmp_path / "train.jsonl"), "--calibrate",
          str(tmp_path / "calibrate.jsonl"), "--log", str(tmp_path / "test.jsonl"), "--html",
          str(tmp_path / "r.html")])
    assert "ProvHunter report" in (tmp_path / "r.html").read_text("utf-8")

import pytest

from provhunter.cli import main


def test_missing_log_gives_a_message(tmp_path):
    missing = str(tmp_path / "nope.jsonl")
    with pytest.raises(SystemExit, match="no log file"):
        main(["detect", "--train", missing, "--calibrate", missing, "--log", missing])

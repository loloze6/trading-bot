"""Tests of the judge inside a run (in_run.py): a run serves a need or not; the answer's readers."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import in_run as IR  # noqa: E402

ANSWER = {"idea": "x", "in the window": {"points": 3.2, "days held in the falls": 9, "on the coins named": {}},
          "outside the window": {"points": 1.1, "days held in the falls": 20}, "reduces the cause": True,
          "confirmed outside": True}


def make_need(root, campaign="c1"):
    d = root / "reasoning" / "need" / f"{campaign}_run"
    d.mkdir(parents=True)
    (d / "need.json").write_text(json.dumps({"sentence": "lose less in the worst falls"}))


def test_a_run_without_a_need_is_not_judged(tmp_path):
    assert IR.run_need("r_run", tmp_path) is None
    assert IR.note("r_run", "001-01_x_1d", "07d_not_profitable", tmp_path) == ""


def test_a_run_serves_one_need_kept_when_resumed(tmp_path):
    make_need(tmp_path)
    make_need(tmp_path, "c2")
    assert IR.start("r_run", "c1", tmp_path) == "c1"
    assert IR.start("r_run", None, tmp_path) == "c1"
    with pytest.raises(SystemExit):
        IR.start("r_run", "c2", tmp_path)
    with pytest.raises(SystemExit):
        IR.start("s_run", "missing", tmp_path)


def test_only_7d_reads_the_answer_and_only_when_it_reduces_the_cause(tmp_path):
    make_need(tmp_path)
    IR.start("r_run", "c1", tmp_path)
    f = IR.judge_file("r_run", "001-01_x_1d", tmp_path)
    f.parent.mkdir(parents=True)
    f.write_text(json.dumps(ANSWER))
    assert "must keep that reduction" in IR.note("r_run", "001-01_x_1d", "07d_not_profitable", tmp_path)
    assert IR.note("r_run", "001-01_x_1d", "07c_rejected", tmp_path) == ""
    f.write_text(json.dumps({**ANSWER, "reduces the cause": False}))
    assert IR.note("r_run", "001-01_x_1d", "07d_not_profitable", tmp_path) == ""


def test_reduces_is_found_by_the_idea_id_and_none_when_not_judged(tmp_path):
    f = IR.judge_file("r_run", "001-01_x_1d", tmp_path)
    f.parent.mkdir(parents=True)
    f.write_text(json.dumps(ANSWER))
    assert IR.reduces("r_run", "001-01_x", tmp_path) is True
    assert IR.reduces("r_run", "001-01", tmp_path) is None or IR.reduces("r_run", "001-01", tmp_path) is True
    assert IR.reduces("r_run", "002-01_y", tmp_path) is None
    assert "reduces the cause (+3.20 in the window" in IR.label(ANSWER)

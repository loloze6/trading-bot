"""Tests of read_test's code (no model call: the call is replaced)."""
import json, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / "common"))
import read_test as rt  # noqa: E402
import lib  # noqa: E402

FIX = HERE / "fixtures" / "reasoning"
IDS = ["E1", "E2", "E3"]


def answer(**kw):
    a = {"outcome_met": "E3", "verdict": "open", "reading": "E1 not met ...", "new_hypotheses": [
        {"aspect": "execution", "statement": "s", "if_true": "t", "if_false": "f", "test_kind": "comparison", "rests_on": "table t, row r"}]}
    a.update(kw)
    return a


def test_parse_reads_a_json_block_and_refuses_prose():
    assert rt.parse("text\n```json\n{\"verdict\": \"open\"}\n```")["verdict"] == "open"
    assert rt.parse("{\"verdict\": \"open\"}")["verdict"] == "open"
    with pytest.raises(rt.Unreadable):
        rt.parse("no json here")


def test_minor_deviations_are_fixed():
    out = rt.check(answer(verdict="**Open**", outcome_met="E3 (mixed)",
                          new_hypotheses=[dict(answer()["new_hypotheses"][0], aspect="Data_Drawn", test_kind="Comparison")]), IDS)
    assert (out["verdict"], out["outcome_met"]) == ("open", "E3")
    assert out["children"][0]["aspect"] == "data drawn" and out["children"][0]["test_kind"] == "comparison"
    assert rt.match_outcome("outcome 2", ["1", "2", "3"]) == "2"
    assert rt.match_outcome("None", IDS) == "none"


def test_none_met_gives_open_and_extra_children_are_cut():
    out = rt.check(answer(outcome_met="none", verdict="rejected", new_hypotheses=answer()["new_hypotheses"] * 5), IDS)
    assert out["verdict"] == "open" and len(out["children"]) == 3


@pytest.mark.parametrize("bad", [dict(verdict="maybe"), dict(outcome_met="E9"), dict(reading=""),
                                 dict(new_hypotheses=[{"aspect": "execution", "statement": "s"}]),
                                 dict(new_hypotheses=[dict(answer()["new_hypotheses"][0], aspect="luck")]),
                                 dict(new_hypotheses=[dict(answer()["new_hypotheses"][0], test_kind="backtest")])])
def test_unreadable_answers_are_refused(bad):
    with pytest.raises(rt.Unreadable):
        rt.check(answer(**bad), IDS)


def test_outcome_ids_use_id_else_position():
    assert rt.outcome_ids({"expected": [{"id": "A"}, {"rule": "x"}, "plain text"]}) == ["A", "2", "3"]


def test_inputs_of_the_fixtures_and_a_pipeline_plan_stops(tmp_path, monkeypatch):
    monkeypatch.setattr(rt, "STEP", tmp_path)
    for h, kind in [("H001", "comparison"), ("H006", "change")]:
        hyp, plan, result, hyps, rel = rt.read_inputs(FIX, "exercise", h)
        assert hyp["id"] == h and plan["kind"] == kind and result and len(hyps) == 6 and rel.endswith(f"{h}.json")
    inp = tmp_path / "in"
    (inp / "diagnosis/c_run/hypotheses").mkdir(parents=True)
    (inp / "plan_test/c_run").mkdir(parents=True)
    (inp / "diagnosis/c_run/hypotheses/H001.json").write_text(json.dumps({"id": "H001"}))
    (inp / "plan_test/c_run/H001.json").write_text(json.dumps({"kind": "pipeline", "expected": []}))
    with pytest.raises(SystemExit):
        rt.read_inputs(inp, "c", "H001")


def test_main_writes_the_verdict_and_numbered_children(tmp_path, monkeypatch):
    monkeypatch.setattr(rt, "STEP", tmp_path)
    calls = []

    def fake_call(model, system, req):
        calls.append(req)
        if len(calls) == 1:
            return "not json", 0.1
        return "```json\n" + json.dumps(answer(new_hypotheses=answer()["new_hypotheses"] * 2)) + "\n```", 0.2
    monkeypatch.setattr(lib, "call", fake_call)
    v = rt.main(["--campaign", "exercise", "--hypothesis", "H001", "--inputs", str(FIX)])
    assert len(calls) == 2 and "could not be read" in calls[1]
    assert "H002" in calls[0] and "trading principles" in calls[0].lower()
    saved = json.loads((tmp_path / "exercise_run/H001.json").read_text())
    assert saved == v and set(saved) == {"hypothesis", "verdict", "outcome_met", "reading", "new_hypotheses", "cost"}
    assert saved["cost"] == 0.3 and saved["new_hypotheses"] == ["H007", "H008"]
    child = json.loads((tmp_path / "exercise_run/hypotheses/H008.json").read_text())
    assert list(child) == list(rt.HYPOTHESIS_FIELDS) and child["parent"] == "H001" and child["source"] == "reading"
    assert child["rests_on"] == "comparison/exercise_run/H001.json: table t, row r"
    assert rt.next_free_number(FIX, "exercise") == 9


def test_the_plans_verdict_for_the_outcome_met_is_applied():
    plan = json.loads((FIX / "plan_test/exercise_run/H001.json").read_text())
    given = rt.outcome_verdicts(plan)
    assert given == {"E1": "supported", "E2": "rejected", "E3": "open"}
    assert rt.check(answer(outcome_met="E2", verdict="open"), IDS, given)["verdict"] == "rejected"


def test_the_definition_is_pasted_without_its_examples_column():
    text = (HERE.parents[2] / "common" / "hypothesis.md").read_text()
    shown = rt.hypothesis_definition(text)
    assert "Example (2026-12-09)" in text and "Example (2026-12-09)" not in shown
    assert "regime-limited ideas rarely get a fair chance" not in shown and "| **execution** |" in shown


def test_a_retest_id_reads_the_cycles_plan_and_an_untestable_plan_stops(tmp_path):
    inp = tmp_path / "in"
    for d in ("diagnosis/c_run/hypotheses", "cycle/c_run/plans", "comparison/c_run", "plan_test/c_run"):
        (inp / d).mkdir(parents=True)
    (inp / "diagnosis/c_run/hypotheses/H001.json").write_text(json.dumps({"id": "H001"}))
    (inp / "cycle/c_run/plans/H001.2.json").write_text(json.dumps({"kind": "comparison", "expected": [{"id": "E1"}]}))
    (inp / "comparison/c_run/H001.2.json").write_text(json.dumps({"x": 1}))
    hyp, plan, result, hyps, rel = rt.read_inputs(inp, "c", "H001.2")
    assert hyp["id"] == "H001" and rel == "comparison/c_run/H001.2.json"
    (inp / "plan_test/c_run/H001.json").write_text(json.dumps({"kind": "untestable", "request": {}, "expected": []}))
    with pytest.raises(SystemExit):
        rt.read_inputs(inp, "c", "H001")


def test_a_supported_verdict_ends_in_its_research_direction():
    """R4: a supported hypothesis is followed by a child of kind pipeline, its gap read in points (a number)."""
    child = {"aspect": "regime", "statement": "s", "if_true": "t", "if_false": "f", "test_kind": "pipeline",
             "rests_on": "all: choppy agitated, flat", "gap_points": "-127.2 points", "gap_evidence": "all: choppy agitated, flat"}
    with pytest.raises(rt.Unreadable, match="research direction"):
        rt.check({"verdict": "supported", "outcome_met": "E1", "reading": "r", "new_hypotheses": []}, ["E1"])
    out = rt.check({"verdict": "supported", "outcome_met": "E1", "reading": "r", "new_hypotheses": [child]}, ["E1"])
    assert out["children"][0]["gap_points"] == 127.2 and out["children"][0]["gap_evidence"]
    out = rt.check({"verdict": "supported", "outcome_met": "E1", "reading": "r",
                    "new_hypotheses": [dict(child, gap_points=None)]}, ["E1"])
    assert out["children"][0]["gap_points"] is None
    assert "change" not in rt.TEST_KINDS or rt.in_frame("regime", "change") is False


def test_the_request_holds_the_frame_and_no_fix():
    """R4: no change to the portfolio is offered as a fix; the aspects in the frame are listed."""
    r = rt.request({"id": "H001"}, {"expected": [{"id": "E1", "rule": "x"}]}, {}, [])
    assert "aspects in the layer's frame" in r and "market, regime, information, ideas, portfolio" in r
    assert "keep_gain" not in r and "fix can be" not in r
    s = (rt.HERE / "system_prompt.md").read_text()
    assert "stronger portfolio" in s and "step back" in s and "gap_points" in s

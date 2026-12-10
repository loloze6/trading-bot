"""Tests of the challenge step's code (no model call: the call is replaced)."""
import json, sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import challenge as c  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures"
GOOD = {"decision": "keep", "checklist": {i: "ok: evidence" for i in c.ITEMS}, "principles": [], "redo": None,
        "why": "Every variant failed."}


def test_inputs_find_the_four_files_and_the_result_by_plan_kind():
    f = c.inputs(FIX, "exercise", "H001")
    assert [k for k in f] == ["hypothesis", "plan", "result", "reading"]
    assert f["result"][0].parts[-3] == "judge" and f["result"][1]
    assert c.inputs(FIX, "exercise", "H002")["result"][0].parts[-3] == "comparison"


def test_a_child_hypothesis_is_read_from_read_test(tmp_path):
    for p, d in ((tmp_path / "read_test/x_run/hypotheses/H009.json", {"id": "H009"}),
                 (tmp_path / "plan_test/x_run/H009.json", {"kind": "pipeline"}),
                 (tmp_path / "read_test/x_run/H009.json", {"verdict": "open"})):
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(d))
    f = c.inputs(tmp_path, "x", "H009")
    assert f["hypothesis"][1] and f["result"][1] is None
    assert "no result file" in c.request(f, tmp_path)


def test_a_missing_file_stops(tmp_path):
    with pytest.raises(SystemExit):
        c.inputs(tmp_path, "x", "H001")


def test_the_request_holds_every_item_principle_and_file():
    r = c.request(c.inputs(FIX, "exercise", "H003"), FIX)
    for i in c.ITEMS:
        assert f"| {i} |" in r
    for n in range(1, c.n_principles() + 1):
        assert f"| P{n} |" in r
    assert c.n_principles() == 10
    for name in ("hypothesis", "plan", "result", "reading"):
        assert f"## The {name} (" in r
    assert "The subject is what the hypothesis's statement names" in r and "random_entry" in r and "sign_across" in r and "a band" in r
    assert "| **market** | what the market itself did" in r and "Example (" not in r      # no examples in prompts


def test_parse_reads_a_fenced_answer_and_refuses_no_json():
    assert c.parse("Here:\n```json\n" + json.dumps(GOOD) + "\n```")["decision"] == "keep"
    with pytest.raises(c.Unreadable):
        c.parse("I would keep it.")


def test_minor_deviations_are_fixed_and_listed():
    d = {"decision": "Reopened", "checklist": {**{i: "ok" for i in c.ITEMS if i != "lookahead"}, "Look-ahead": "ok"},
         "principles": [{"principle": "P 5 (a result at one setting)", "why": "one setting"}, "P1"],
         "redo": {"kind": "comparison", "spec": {"subject": "trade", "measure": "best gain", "split": "markets",
                                                  "baseline": "random", "test": "sign test"},
                  "expected": "reverses if above random"}}
    decision, checklist, principles, redo, why, fixed = c.check(d, 10)
    assert decision == "reopen" and set(checklist) == set(c.ITEMS)
    assert [p["principle"] for p in principles] == ["P5", "P1"]
    s = redo["spec"]
    assert (s["subject"], s["measure"], s["split"], s["baseline"], s["test"]) == \
        ("trades", "best_gain", ["market"], "random_entry", "sign_across")
    assert s["filter"] == {"coins": "all", "sides": "all"} and s["parts"] == "all"
    assert redo["expected"] == ["reverses if above random"] and len(fixed) >= 7


def test_a_redo_is_a_comparison_only():
    """R4: the layer never tests a change of the portfolio or a replay of a rule; the request pastes the frame, not
    the change's or the replay's vocabulary."""
    for redo in ({"kind": "modify", "strategies": "all", "modifier": {"name": "own_results", "setting": 60}, "expected": ["x"]},
                 {"kind": "change", "change": {"kind": "remove", "strategies": ["a"]}, "expected": ["x"]},
                 {"kind": "replay", "replay": {"part": "step5"}, "expected": ["x"]}):
        with pytest.raises(c.Unreadable, match="never tests a change or a replay"):
            c.check(dict(GOOD, decision="reopen", redo=redo), 10)
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for p, v in ((root / "diagnosis/x_run/hypotheses/H001.json", {"id": "H001"}),
                     (root / "plan_test/x_run/H001.json", {"kind": "comparison"}),
                     (root / "comparison/x_run/H001.json", {"tables": {}}),
                     (root / "read_test/x_run/H001.json", {"verdict": "supported"})):
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(v))
        r = c.request(c.inputs(root, "x", "H001"), root)
        assert "The layer's frame" in r and "out of frame" in r and "modifier" not in r and "chosen_on" not in r
    s = (c.HERE / "system_prompt.md").read_text()
    assert "stronger portfolio" in s and "measured evidence" in s and "one episode" in s


@pytest.mark.parametrize("bad", [
    dict(GOOD, decision="maybe"),
    dict(GOOD, checklist={i: "ok" for i in c.ITEMS[:-1]}),
    dict(GOOD, decision="reopen", redo=None),
    dict(GOOD, decision="reopen", redo={"kind": "comparison", "spec": {"subject": "ideas", "measure": "sharpe"}}),
    dict(GOOD, decision="reopen", redo={"kind": "change", "change": {"kind": "modify", "modifier": None}}),
    dict(GOOD, decision="reopen", redo={"kind": "comparison", "spec": {"subject": "portfolio", "measure": "mean",
                                                                         "split": ["year", "coin", "side"]}}),
])
def test_major_faults_are_unreadable(bad):
    with pytest.raises(c.Unreadable):
        c.check(bad, 10)


def test_a_keep_with_a_redo_stands():
    decision, *_, redo, why, fixed = c.check(dict(GOOD, redo={"kind": "comparison"}), 10)
    assert decision == "keep" and redo == {"kind": "comparison"} and any("information" in f for f in fixed)


def test_run_asks_again_once_then_writes_the_file_and_index(tmp_path):
    answers = iter(["no json here", json.dumps(dict(GOOD, principles=[{"principle": "P4", "why": "swing"}]))])
    asked = []

    def fake(model, system, req):
        asked.append(req)
        return next(answers), 0.25

    out = c.run("exercise", "H006", root=FIX, out_root=tmp_path, call=fake)
    assert len(asked) == 2 and "could not be used" in asked[1]
    f = tmp_path / "exercise_run" / "H006.json"
    d = json.loads(f.read_text())
    assert d == out and d["decision"] == "keep" and d["cost"] == 0.5 and list(d["checklist"]) == c.ITEMS
    assert {"hypothesis", "decision", "checklist", "principles", "redo", "cost"} <= set(d)
    assert "| H006 | keep | P4 | - | 0.5000 |" in (tmp_path / "exercise_run" / "INDEX.md").read_text()


def test_run_stops_after_two_unreadable_answers(tmp_path):
    with pytest.raises(SystemExit):
        c.run("exercise", "H006", root=FIX, out_root=tmp_path, call=lambda m, s, r: ("nothing", 0.1))
    assert (tmp_path / "exercise_run" / "H006.unreadable_2.txt").exists()


def test_a_retest_reads_its_hypothesis_and_the_cycles_plan(tmp_path):
    """A test id H001.2: the hypothesis is H001's; the plan is the cycle's copy of the redo (reasoning/README.md)."""
    import json as _json
    run = tmp_path / "diagnosis" / "c_run" / "hypotheses"; run.mkdir(parents=True)
    (run / "H001.json").write_text(_json.dumps({"id": "H001"}))
    plans = tmp_path / "cycle" / "c_run" / "plans"; plans.mkdir(parents=True)
    (plans / "H001.2.json").write_text(_json.dumps({"kind": "comparison"}))
    rt = tmp_path / "read_test" / "c_run"; rt.mkdir(parents=True)
    (rt / "H001.2.json").write_text(_json.dumps({"verdict": "open"}))
    files = c.inputs(tmp_path, "c", "H001.2")
    assert files["hypothesis"][0].name == "H001.json" and files["plan"][0] == plans / "H001.2.json"
    assert files["result"][0] == tmp_path / "comparison" / "c_run" / "H001.2.json"


def test_a_redo_the_comparison_tool_refuses_is_refused():
    """The redo's spec passes the tool's own check, or the answer is sent back (the first campaign stopped on H030.2)."""
    assert c.tool_check({"subject": "trades", "measure": "best_gain", "baseline": "holding"}) is not None
    assert c.tool_check({"subject": "strategies", "measure": "sharpe", "baseline": "holding"}) is None


def test_the_request_carries_the_earlier_tests():
    """A retest's challenge sees the tests that did not settle the hypothesis, and the rule against repeating them."""
    req = c.request({}, Path("."), [{"test": "H001", "verdict": "open"}])
    assert "earlier tests" in req and "never the same test again" in req and '"test": "H001"' in req
    assert "earlier tests" not in c.request({}, Path("."), [])

"""The cycle's tests: the proof of reasoning/cycle/card.md, "Done when", with the stubs of stubs/ (no model, no data)."""
import json, subprocess, sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cycle as C  # noqa: E402

STUBS = C.load_steps(HERE / "stubs" / "steps.json")


def hyp(i, aspect, kind):
    return {"id": f"H{i:03d}", "aspect": aspect, "statement": f"statement {i}", "if_true": "t", "if_false": "f",
            "test_kind": kind}


def campaign(tmp_path, fixture, name="t"):
    (tmp_path / "fixture.json").write_text(json.dumps(fixture))
    return C.Campaign(name, root=tmp_path, scripts=STUBS, python=sys.executable)


def calls(tmp_path):
    p = tmp_path / "calls.log"
    return p.read_text().split("\n")[:-1] if p.exists() else []


def entry(i, aspect, kind, verdicts=0, status="open"):
    return {"id": f"H{i:03d}", "aspect": aspect, "status": status, "next_kind": kind,
            "tests": [{"verdict": "supported"}] * verdicts}


# 1. The choose rule on a hand-made register
def test_choose_untested_aspect_first():
    reg = {e["id"]: e for e in [entry(1, "market", "comparison", verdicts=1, status="supported"),
                                entry(2, "market", "comparison"), entry(3, "information", "pipeline")]}
    assert C.choose(reg)["id"] == "H003"


def test_choose_cheapest_kind_then_oldest():
    reg = {e["id"]: e for e in [entry(1, "regime", "change"), entry(2, "regime", "comparison"),
                                entry(3, "regime", "comparison"), entry(4, "regime", "pipeline")]}
    assert C.choose(reg)["id"] == "H002"
    del reg["H002"]
    assert C.choose(reg)["id"] == "H003"
    del reg["H003"]
    assert C.choose(reg)["id"] == "H001"
    reg["H001"]["status"] = "rejected"
    assert C.choose(reg)["id"] == "H004"
    reg["H004"]["status"] = "awaiting the pipeline"
    assert C.choose(reg) is None


def test_choose_rule_costs_as_pipeline():
    reg = {e["id"]: e for e in [entry(1, "judge", "pipeline"), entry(2, "judge", "rule"), entry(3, "judge", "change")]}
    assert C.choose(reg)["id"] == "H003"                                 # change before rule and pipeline
    del reg["H003"]
    assert C.choose(reg)["id"] == "H001"                                 # rule and pipeline equal: the oldest
    del reg["H001"]
    assert C.choose(reg)["id"] == "H002"


def test_choose_reopened_comes_back_with_its_redo(tmp_path):
    redo = {"kind": "change", "change": {"kind": "remove", "portfolio": None, "strategies": ["018-05"],
                                         "modifier": None, "candidate": None}, "expected": ["helps on all years"]}
    camp = campaign(tmp_path, {"diagnosis": [hyp(1, "portfolio", "comparison")],
                               "challenges": {"H001": {"decision": "reopen", "redo": redo}}})
    C.Cycle(camp, turns=1).run()
    e = camp.register()["H001"]
    assert (e["status"], e["redo"], e["next_test"], e["next_kind"]) == ("open", redo, "H001.2", "change")
    C.Cycle(camp, turns=2).run()
    plan = json.loads((camp.dir / "plans" / "H001.2.json").read_text())
    assert {k: plan[k] for k in redo} == redo
    assert "plan_test H001.2" not in calls(tmp_path)                      # copied, not planned again
    assert calls(tmp_path)[-3:] == ["judge H001.2", "read_test H001.2", "challenge H001.2"]
    assert camp.register()["H001"]["status"] == "supported"


FOUR = [hyp(1, "market", "comparison"), hyp(2, "regime", "change"), hyp(3, "execution", "comparison"),
        hyp(4, "portfolio", "change"), hyp(5, "ideas", "comparison")]


# 2. A campaign of 4 turns
def test_campaign_four_turns(tmp_path):
    camp = campaign(tmp_path, {"cost": 0.1, "diagnosis": FOUR, "judge": {"H002": "helps"}})
    reason, code = C.Cycle(camp, turns=4).run()
    assert code == 0 and reason.startswith("the turns")
    seq = ["diagnosis t"]
    for h, run in (("H001", "comparison"), ("H003", "comparison"), ("H005", "comparison"), ("H002", "judge")):
        seq += [f"plan_test {h}", f"{run} {h}", f"read_test {h}", f"challenge {h}"]
    assert calls(tmp_path) == seq
    lines = [json.loads(l) for l in (camp.dir / "journal.jsonl").read_text().splitlines()]
    assert [l["step"] for l in lines if l["action"] == "called"] == [s.split()[0] for s in seq]
    assert lines[-1]["step"] == "stop"
    assert round(sum(l["usd"] for l in lines), 6) == 1.7
    reg = json.loads((camp.dir / "hypotheses.json").read_text())
    assert {e["id"]: e["status"] for e in reg} == {"H001": "supported", "H002": "supported", "H003": "supported",
                                                   "H004": "open", "H005": "supported"}
    index = (camp.dir / "INDEX.md").read_text()
    assert sum(1 for l in index.splitlines() if l.startswith("| ") and l[2].isdigit()) == 4
    report = (camp.dir / "report.md").read_text()
    assert "H002 (regime)" in report and '"name": "stub"' in report        # the judge found it helpful


# 3. The budget, then the resume
def test_budget_and_resume(tmp_path):
    camp = campaign(tmp_path, {"cost": 0.1, "diagnosis": FOUR})
    reason, _ = C.Cycle(camp, budget=0.35).run()
    assert reason.startswith("the budget") and "before challenge on H001" in reason
    assert calls(tmp_path) == ["diagnosis t", "plan_test H001", "comparison H001", "read_test H001"]
    lines = [json.loads(l) for l in (camp.dir / "journal.jsonl").read_text().splitlines()]
    assert lines[-1]["step"] == "stop" and round(sum(l["usd"] for l in lines), 6) == 0.4
    reason, _ = C.Cycle(camp, budget=10).run()
    assert reason == "no open hypothesis remains"
    log = calls(tmp_path)
    assert len(log) == len(set(log)) == 1 + 4 * 5                         # each (step, test) called once
    assert log[4] == "challenge H001"                                    # the stopped turn finished first
    index = (camp.dir / "INDEX.md").read_text()
    assert C.Cycle(camp).finished_turns() == 5
    assert "| 1 | H001 | market | comparison | supported, keep | 0.40 |" in index   # the turn's USD across both calls


# 4b. A rule plan is the operator's: reported, not run
def test_rule_plan_awaits_the_operator(tmp_path):
    camp = campaign(tmp_path, {"diagnosis": [hyp(1, "judge", "rule"), hyp(2, "market", "comparison")]})
    reason, _ = C.Cycle(camp).run()
    assert reason == "no open hypothesis remains"
    assert calls(tmp_path) == ["diagnosis t", "plan_test H002", "comparison H002", "read_test H002",
                               "challenge H002", "plan_test H001"]
    assert camp.register()["H001"]["status"] == "awaiting the operator"
    report = (camp.dir / "report.md").read_text()
    assert "## Rule changes proposed" in report and "- H001 (judge): a rule change for H001" in report
    assert "| judge | 0 | not tested: H001 awaiting the operator;" in report
    assert "| 1 | H002 |" in (camp.dir / "INDEX.md").read_text() and "| 2 | H001 | judge | rule | awaiting the operator |" in (camp.dir / "INDEX.md").read_text()


# 4. A pipeline plan and an untestable plan are reported, not run
def test_pipeline_and_untestable(tmp_path):
    camp = campaign(tmp_path, {"diagnosis": [hyp(1, "ideas", "pipeline"), hyp(2, "information", "comparison")],
                               "plans": {"H002": {"kind": "untestable"}}})
    reason, _ = C.Cycle(camp).run()
    assert reason == "no open hypothesis remains"
    assert calls(tmp_path) == ["diagnosis t", "plan_test H002", "plan_test H001"]
    reg = camp.register()
    assert reg["H001"]["status"] == "awaiting the pipeline" and reg["H002"]["status"] == "untestable"
    report = (camp.dir / "report.md").read_text()
    assert "- H001 (ideas): a brief for H001" in report
    assert "- H002 (information): funding for H002" in report


# 5. The report lists the aspects not tested
def test_report_aspects(tmp_path):
    camp = campaign(tmp_path, {"diagnosis": FOUR})
    C.Cycle(camp, turns=2).run()
    report = (camp.dir / "report.md").read_text()
    assert "Tested: 2 of 10 (market, execution)" in report
    for a in ["data drawn", "information", "regime", "ideas", "test", "judge", "portfolio", "sizing"]:
        assert f"| {a} | 0 | not tested" in report
    assert "| regime | 0 | not tested: H002 open; next: its turn |" in report
    assert "| sizing | 0 | not tested: no hypothesis yet; next: a hypothesis to write" in report
    assert "dead end" not in report.lower()


def test_failure_stops(tmp_path):
    camp = campaign(tmp_path, {"diagnosis": [hyp(1, "regime", "change")], "fail": ["judge"]})
    reason, code = C.Cycle(camp).run()
    assert code == 1 and reason.startswith("judge on H001: its helper failed (exit 1)")
    reason, code = C.Cycle(camp).run()                                 # resumed: the failed step is called again
    assert calls(tmp_path).count("judge H001") == 2 and calls(tmp_path).count("plan_test H001") == 1


def test_command_line(tmp_path):
    (tmp_path / "fixture.json").write_text(json.dumps({"diagnosis": FOUR[:1]}))
    p = subprocess.run([sys.executable, str(HERE / "cycle.py"), "--campaign", "cli", "--python", sys.executable,
                        "--steps", str(HERE / "stubs" / "steps.json"), "--root", str(tmp_path)],
                       capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert (tmp_path / "cycle" / "cli_run" / "report.md").exists()
    for bad in (["--campaign", "x_run"], ["--campaign", "x", "--budget", "0"], ["--campaign", "x", "--turns", "0"]):
        assert subprocess.run([sys.executable, str(HERE / "cycle.py")] + bad, capture_output=True).returncode != 0


def test_choose_a_never_tested_hypothesis_before_a_retest():
    """Within an aspect, a hypothesis never tested comes before a retest, even a cheaper or older one (the first
    campaign: retests of a few hypotheses took 12 of 30 turns)."""
    retest = entry(1, "execution", "comparison")
    retest["tests"] = [{"verdict": "open"}]
    reg = {e["id"]: e for e in [retest, entry(2, "execution", "change"), entry(3, "market", "comparison", verdicts=1, status="supported")]}
    assert C.choose(reg)["id"] == "H002"

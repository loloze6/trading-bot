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
    """The layer's kinds (R4): a comparison before a pipeline, then the oldest; nothing but open is chosen."""
    reg = {e["id"]: e for e in [entry(1, "regime", "pipeline"), entry(2, "regime", "comparison"),
                                entry(3, "regime", "comparison")]}
    assert C.choose(reg)["id"] == "H002"
    del reg["H002"]
    assert C.choose(reg)["id"] == "H003"
    del reg["H003"]
    assert C.choose(reg)["id"] == "H001"
    for s in ("research direction", "out of frame", "waiting for its parent"):
        reg["H001"]["status"] = s
        assert C.choose(reg) is None


def test_choose_reopened_comes_back_with_its_redo(tmp_path):
    redo = {"kind": "comparison", "spec": {"subject": "strategies", "measure": "mean", "split": ["coin_regime"],
                                           "baseline": "holding"}, "expected": ["reverses if below holding"]}
    camp = campaign(tmp_path, {"diagnosis": [hyp(1, "portfolio", "comparison")],
                               "challenges": {"H001": {"decision": "reopen", "redo": redo}}})
    C.Cycle(camp, turns=1).run()
    e = camp.register()["H001"]
    assert (e["status"], e["redo"], e["next_test"], e["next_kind"]) == ("open", redo, "H001.2", "comparison")
    C.Cycle(camp, turns=2).run()
    plan = json.loads((camp.dir / "plans" / "H001.2.json").read_text())
    assert {k: plan[k] for k in redo} == redo
    assert "plan_test H001.2" not in calls(tmp_path)                      # copied, not planned again
    assert calls(tmp_path)[-3:] == ["comparison H001.2", "read_test H001.2", "challenge H001.2"]
    assert camp.register()["H001"]["status"] == "supported"


FOUR = [hyp(1, "market", "comparison"), hyp(2, "regime", "comparison"), hyp(3, "information", "comparison"),
        hyp(4, "portfolio", "comparison"), hyp(5, "ideas", "comparison")]


# 2. A campaign of 4 turns
def test_campaign_four_turns(tmp_path):
    camp = campaign(tmp_path, {"cost": 0.1, "diagnosis": FOUR})
    reason, code = C.Cycle(camp, turns=4).run()
    assert code == 0 and reason.startswith("the turns")
    seq = ["diagnosis t"]
    for h, run in (("H001", "comparison"), ("H002", "comparison"), ("H003", "comparison"), ("H004", "comparison")):
        seq += [f"plan_test {h}", f"{run} {h}", f"read_test {h}", f"challenge {h}"]
    assert calls(tmp_path) == seq
    lines = [json.loads(l) for l in (camp.dir / "journal.jsonl").read_text().splitlines()]
    assert [l["step"] for l in lines if l["action"] == "called"] == [s.split()[0] for s in seq]
    assert lines[-1]["step"] == "stop"
    assert round(sum(l["usd"] for l in lines), 6) == 1.7
    reg = json.loads((camp.dir / "hypotheses.json").read_text())
    assert {e["id"]: e["status"] for e in reg} == {"H001": "supported", "H002": "supported", "H003": "supported",
                                                   "H004": "supported", "H005": "open"}
    index = (camp.dir / "INDEX.md").read_text()
    assert sum(1 for l in index.splitlines() if l.startswith("| ") and l[2].isdigit()) == 4
    report = (camp.dir / "report.md").read_text()
    assert report.rstrip().split("\n## ")[-1].startswith("The research directions, ranked")   # the report ends with them
    assert "None yet: supported H001, H002, H003, H004" in report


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


# 4. A supported hypothesis ends in its research direction; an untestable plan is reported, not run
def test_a_supported_hypothesis_ends_in_a_ranked_direction(tmp_path):
    """R4: read_test writes a pipeline child with its gap; the child waits for its parent's verdict, then its plan is
    written as a direction file for run_brief; the report ends with the directions ranked by their gap."""
    child = {"id": "H004", "aspect": "regime", "statement": "a gap in falling calm, short", "if_true": "t",
             "if_false": "f", "test_kind": "pipeline", "gap_points": 59.8, "gap_evidence": "all: falling calm, flat"}
    small = dict(child, id="H005", gap_points=12.5, statement="a smaller gap")
    unmeasured = dict(child, id="H006", gap_points=None, statement="no size")
    camp = campaign(tmp_path, {"diagnosis": [hyp(1, "regime", "comparison"), hyp(2, "market", "comparison"),
                                             hyp(3, "ideas", "comparison")],
                               "readings": {"H001": {"new_hypotheses": [child]}, "H002": {"new_hypotheses": [small, unmeasured]},
                                            "H003": {"verdict": "rejected"}},
                               "challenges": {"H002": {"decision": "reopen", "redo": {"kind": "comparison", "spec": {}}}}})
    C.Cycle(camp, turns=3).run()
    reg = camp.register()
    assert reg["H004"]["status"] == "open" and reg["H005"]["status"] == "waiting for its parent"   # H002 reopened
    # the gap size is written by code from the diagnosis (common/portfolio_gap.md), not taken from the reading: the
    # portfolio's loss in the box's market state over its falls, carried by the sides other than the box's own
    facts = {"comparisons": [{"name": "falls_by_box", "result": {"tables": {"all": {"rows": [
        {"fall": "fall 1", "box": "falling calm, long", "measure": -50.0},
        {"fall": "fall 2", "box": "falling calm, long", "measure": -9.8},
        {"fall": "fall 1", "box": "falling calm, short", "measure": -3.0},
        {"fall": "outside", "box": "falling calm, long", "measure": -100.0}]}}}}]}
    (camp.step_dir("diagnosis") / "facts.json").write_text(json.dumps(facts))
    C.Cycle(camp, turns=4).run()
    assert camp.register()["H004"]["status"] == "research direction"
    d = json.loads((camp.dir / "directions" / "H004.json").read_text())
    assert d["target_box"] == "falling calm, short" and d["gap_points"] == 59.8 and d["rank"] == 1
    theme = (camp.dir / "directions" / "H004.theme.txt").read_text()
    assert theme.startswith("a theme for H004") and "lost 62.80 points of return in falling calm markets" in theme
    assert "earns when the portfolio loses" in theme and d["gap_reading"] == "all: falling calm, flat"
    assert '--target-box "falling calm, short"' in d["command"] and "--theme \"$(cat " in d["command"]
    report = (camp.dir / "report.md").read_text()
    assert report.rstrip().split("\n## ")[-1].startswith("The research directions, ranked")
    assert "| 1 | H004 (from H001) | 59.8 | falling calm, short | price |" in report
    assert "Directions waiting for their parent's verdict: H005 (parent H002), H006 (parent H002)." in report


def test_directions_are_ranked_by_their_gap(tmp_path):
    camp = campaign(tmp_path, {"diagnosis": []})
    d = camp.dir / "directions"
    d.mkdir(parents=True)
    for h, g in (("H007", None), ("H003", 10.0), ("H009", 40.0), ("H002", 10.0)):
        (d / f"{h}.json").write_text(json.dumps({"hypothesis": h, "gap_points": g}))
    assert [r["hypothesis"] for r in C.ranked_directions(camp)] == ["H009", "H002", "H003", "H007"]
    assert json.loads((d / "H007.json").read_text())["rank"] == 4


def test_out_of_frame_is_listed_never_tested(tmp_path):
    camp = campaign(tmp_path, {"diagnosis": [dict(hyp(1, "sizing", "rule"), status="out of frame"),
                                             hyp(2, "information", "comparison"), hyp(3, "ideas", "comparison")],
                               "plans": {"H002": {"kind": "untestable"}}})
    reason, _ = C.Cycle(camp).run()
    assert reason == "no open hypothesis remains"
    assert "plan_test H001" not in calls(tmp_path)
    reg = camp.register()
    assert reg["H001"]["status"] == "out of frame" and reg["H002"]["status"] == "untestable"
    report = (camp.dir / "report.md").read_text()
    assert "- H001 (sizing, rule): statement 1" in report and "- H002 (information): funding for H002" in report


# 5. The report lists the aspects not tested
def test_report_aspects(tmp_path):
    camp = campaign(tmp_path, {"diagnosis": FOUR})
    C.Cycle(camp, turns=2).run()
    report = (camp.dir / "report.md").read_text()
    assert "Tested: 2 of 5 (market, regime)" in report
    for a in ["information", "ideas", "portfolio"]:
        assert f"| {a} | 0 | not tested" in report
    assert "| information | 0 | not tested: H003 open; next: its turn |" in report
    assert "| sizing |" not in report
    assert "dead end" not in report.lower()


def test_failure_stops(tmp_path):
    camp = campaign(tmp_path, {"diagnosis": [hyp(1, "regime", "comparison")], "fail": ["comparison"]})
    reason, code = C.Cycle(camp).run()
    assert code == 1 and reason.startswith("comparison on H001: its helper failed (exit 1)")
    reason, code = C.Cycle(camp).run()                                 # resumed: the failed step is called again
    assert calls(tmp_path).count("comparison H001") == 2 and calls(tmp_path).count("plan_test H001") == 1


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
    reg = {e["id"]: e for e in [retest, entry(2, "execution", "pipeline"), entry(3, "market", "comparison", verdicts=1, status="supported")]}
    assert C.choose(reg)["id"] == "H002"

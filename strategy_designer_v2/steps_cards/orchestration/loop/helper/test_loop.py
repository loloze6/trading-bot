"""Tests of loop's own logic (no model call, no backtest): stopping, failures, the goal mark, the turns."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import loop  # noqa: E402


def test_stopping():
    assert loop.stop_reason(None, 99.0, [{"idea": "x"}]) is None                      # no budget: no limit
    assert loop.stop_reason(3.0, 3.2, [{"idea": "x"}]).startswith("budget reached")
    assert loop.stop_reason(3.0, 1.0, []) == "no candidate left"


def test_goal_mark():
    assert loop.goal({"step5": "confirmed (+2.20)", "step6": "profitable enough"})
    assert not loop.goal({"step5": "confirmed (+2.20)", "step6": "not profitable enough (failed: Calmar)"})
    assert not loop.goal(None)


def test_turns_spend_and_failures(tmp_path):
    (tmp_path / "run_idea" / "x_run").mkdir(parents=True)
    (tmp_path / "run_idea" / "x_run" / "table.json").write_text(json.dumps([{"idea": "a", "cost": 1.25}, {"idea": "b", "cost": 0.5}]))
    assert loop.spent("x_run", tmp_path) == 1.75
    loop.log_turn("x_run", {"turn": 1, "idea": "a"}, tmp_path)
    loop.log_turn("x_run", {"idea": "c", "outcome": "failed: step 3 wrote no plan"}, tmp_path)
    loop.log_turn("x_run", {"stop": "budget reached", "spent": 1.75}, tmp_path)
    assert len(loop.turns("x_run", tmp_path)) == 3 and loop.failed("x_run", tmp_path) == {"c"}
    assert loop.next_turn("x_run", tmp_path) == 2                  # stop and failure lines are not turns


def test_the_queue_marks_a_goal(tmp_path):
    (tmp_path / "run_idea" / "x_run").mkdir(parents=True)
    (tmp_path / "run_idea" / "x_run" / "table.json").write_text(json.dumps(
        [{"idea": "a", "cost": 1.0, "step5": "confirmed (+2.2)", "step6": "profitable enough"}]))
    loop.write_queue("x_run", [{"idea": "b", "line": "7.e", "generation": 1, "record": 0.75, "score": 0.375, "status": "candidate"},
                               {"idea": "a", "line": "step 2", "generation": 0, "record": 0.25, "score": 0.25, "status": "tested"}], tmp_path)
    q = (tmp_path / "loop" / "x_run" / "queue.md").read_text()
    assert "| 1 | b | 7.e |" in q and "GOAL REACHED" in q and "Spent: 1.00 USD" in q


def test_an_idea_stopped_mid_run_is_unfinished(tmp_path):
    (tmp_path / "run_idea" / "x_run").mkdir(parents=True)
    (tmp_path / "run_idea" / "x_run" / "table.json").write_text(json.dumps([{"idea": "a", "cost": 1.0}]))
    loop.log_turn("x_run", {"turn": 1, "idea": "a"}, tmp_path)
    loop.log_turn("x_run", {"turn": 2, "idea": "b"}, tmp_path)          # stopped before its row was written
    loop.log_turn("x_run", {"turn": 3, "idea": "c"}, tmp_path)
    loop.log_turn("x_run", {"idea": "c", "outcome": "failed: step 3 wrote no plan"}, tmp_path)
    assert loop.unfinished("x_run", tmp_path) == ["b"]



def test_the_components_step_is_called_every_10_turns_and_before_stopping(tmp_path, monkeypatch):
    root = tmp_path / "orchestration"
    for i in range(1, 12):
        loop.log_turn("x_run", {"turn": i, "idea": f"i{i}"}, root)
    assert loop.turns_since_components("x_run", root) == 11
    loop.log_turn("x_run", {"components": "3 wishes answered", "outcome": "ok"}, root)
    loop.log_turn("x_run", {"turn": 12, "idea": "i12"}, root)
    assert loop.turns_since_components("x_run", root) == 1
    # its cost counts in the run's spend
    (root / "run_idea" / "x_run").mkdir(parents=True)
    (root / "run_idea" / "x_run" / "table.json").write_text(json.dumps([{"idea": "a", "cost": 1.0}]))
    (tmp_path / "components").mkdir()
    (tmp_path / "components" / "journal.jsonl").write_text(
        json.dumps({"run": "x_run", "usd": 0.5}) + "\n" + json.dumps({"run": "y_run", "usd": 9.0}) + "\n")
    assert loop.spent("x_run", root) == 1.5
    # when it is due
    args = type("A", (), {"run": "x_run"})()
    monkeypatch.setattr(loop, "ORCH", root)
    monkeypatch.setattr(loop.wishes, "open_wishes", lambda runs, root=None: [("x_run", "p", "w", "t")])
    assert not loop.components_due(args, None)                       # 1 turn since its last call
    assert loop.components_due(args, "no candidate left")            # but the loop would stop
    loop.log_turn("x_run", {"components": "failed", "outcome": "failed (exit 1)"}, root)
    assert not loop.components_due(args, "no candidate left", asked_here=True)   # never twice in one call of the loop
    assert loop.components_due(args, "no candidate left")            # E35: the next call of the loop asks it again, once
    loop.log_turn("x_run", {"components": "1 built", "outcome": "ok"}, root)
    assert not loop.components_due(args, "no candidate left")        # it answered: no turn since, not asked again
    monkeypatch.setattr(loop.wishes, "open_wishes", lambda runs, root=None: [])
    for i in range(13, 25):
        loop.log_turn("x_run", {"turn": i, "idea": f"i{i}"}, root)
    assert not loop.components_due(args, None)                       # no open wish: nothing to call


def test_a_turn_line_carries_a_full_utc_timestamp(tmp_path):
    import re
    loop.log_turn("x_run", {"turn": 1, "idea": "a"}, tmp_path)
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", loop.turns("x_run", tmp_path)[0]["at"])


def test_a_failed_components_call_is_not_a_failed_idea(tmp_path):
    """Night 1h (2026-11-19): a components call that ended in failure is a line with no idea; failed() read it as one."""
    loop.log_turn("x_run", {"turn": 1, "idea": "a"}, tmp_path)
    loop.log_turn("x_run", {"components": "x_run | p | W | cannot build", "outcome": "failed (exit -15)"}, tmp_path)
    loop.log_turn("x_run", {"idea": "c", "outcome": "failed: step 3 wrote no plan"}, tmp_path)
    assert loop.failed("x_run", tmp_path) == {"c"}


def test_an_idea_turned_again_after_its_row_is_unfinished_until_its_row_is_written_again(tmp_path):
    """017-02 (intraday_1h_run, 2026-11-19): refused at step 3 (a row), unblocked by the components step, turned again,
    cut before its backtest: unfinished, though it has a row. A row without its end time (written before) counts as
    finished, as before."""
    d = tmp_path / "run_idea" / "x_run"
    d.mkdir(parents=True)
    log = tmp_path / "loop" / "x_run"
    log.mkdir(parents=True)
    turns = [{"at": "2026-11-19T00:10:00Z", "turn": 1, "idea": "a"}, {"at": "2026-11-19T00:20:00Z", "turn": 2, "idea": "b"},
             {"at": "2026-11-19T08:50:00Z", "turn": 3, "idea": "a"}]
    (log / "loop.jsonl").write_text("".join(json.dumps(x) + "\n" for x in turns))
    rows = [{"idea": "a", "finished_at": "2026-11-19T00:13:00Z"}, {"idea": "b"}]
    (d / "table.json").write_text(json.dumps(rows))
    assert loop.unfinished("x_run", tmp_path) == ["a"]
    rows[0]["finished_at"] = "2026-11-19T09:30:00Z"                   # run_idea finished it: its row written again
    (d / "table.json").write_text(json.dumps(rows))
    assert loop.unfinished("x_run", tmp_path) == []



def test_a_retry_line_makes_a_failed_idea_a_candidate_again(tmp_path):
    loop.log_turn("x_run", {"idea": "c", "outcome": "failed: model call failed"}, tmp_path)
    assert loop.failed("x_run", tmp_path) == {"c"}
    loop.log_turn("x_run", {"idea": "c", "outcome": "retry: its failure was the model service's, not the idea's"}, tmp_path)
    assert loop.failed("x_run", tmp_path) == set()


def test_a_refused_call_stops_the_loop_and_marks_nothing_failed(tmp_path):
    (tmp_path / "run_idea" / "x_run").mkdir(parents=True)
    (tmp_path / "run_idea" / "x_run" / "table.json").write_text("[]")
    assert not loop.refused("x_run", "a", 1, ["a bug"], tmp_path)
    assert loop.refused("x_run", "a", loop.SERVICE_REFUSED, ["model call refused by the service: limit"], tmp_path)
    t = loop.turns("x_run", tmp_path)
    assert t[-1]["stop"].startswith(loop.REFUSED) and loop.failed("x_run", tmp_path) == set()


def test_a_resumed_idea_does_not_run_past_the_budget(tmp_path, monkeypatch):
    # night 3: ideas re-admitted by retry lines counted as unfinished and ran before the budget check (58 of 35 USD)
    monkeypatch.setattr(loop, "ORCH", tmp_path)
    run = "x_run"
    (tmp_path / "run_idea" / run).mkdir(parents=True)
    (tmp_path / "run_idea" / run / "table.json").write_text(json.dumps([{"idea": "done", "cost": 40.0}]))
    monkeypatch.setattr(loop, "table_rows", lambda r, root=tmp_path: json.loads((tmp_path / "run_idea" / run / "table.json").read_text()))
    monkeypatch.setattr(loop, "spent", lambda r, root=tmp_path: 40.0)
    monkeypatch.setattr(loop, "unfinished", lambda r, root=tmp_path: ["a"])
    monkeypatch.setattr(loop.select_next, "written_in", lambda r: [tmp_path / "a.md"])
    called = []
    monkeypatch.setattr(loop, "call_run_idea", lambda *a, **k: called.append(a) or (0, [""]))
    monkeypatch.setattr(loop, "log_turn", lambda r, e, root=tmp_path: None)
    monkeypatch.setattr(sys, "argv", ["loop.py", "--run", run, "--python", "py", "--budget", "35"])
    loop.main()
    assert called == []                                              # stopped on the budget before the resumed idea


def test_each_discovery_becomes_a_brief_once(tmp_path, monkeypatch):
    """Topic 50: a discovery a line wrote (07?_*/<run>/<backtest>/discoveries/) goes through step 1 and step 2 once;
    logged in loop.jsonl; a refused model call stops the loop and leaves the discovery for the resume."""
    from types import SimpleNamespace
    steps, orch = tmp_path / "steps", tmp_path / "steps" / "orchestration"
    for n in ("031-01_x.g1_weekday-carry", "031-02_y.e1_other"):
        f = steps / "07g_patterns" / "x_run" / "031-01_x_1d" / "discoveries" / f"{n}.md"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("The pattern: ...")
    calls = []
    monkeypatch.setattr(loop.run_brief, "write_brief", lambda run, source, model=None: (calls.append(source.stem) or Path(f"040_{source.stem}.md"), None))
    monkeypatch.setattr(loop.run_brief, "write_ideas", lambda run, brief, model=None: ([Path("040-01_a.md")], None))
    args = SimpleNamespace(run="x_run", budget=None, model=None)
    assert loop.brief_discoveries(args, steps, orch) and loop.brief_discoveries(args, steps, orch)
    assert calls == ["031-01_x.g1_weekday-carry", "031-02_y.e1_other"]                 # once each
    lines = [t for t in loop.turns("x_run", orch) if "discovery" in t]
    assert [t["ideas"] for t in lines] == [1, 1] and all(t["outcome"] == "ok" for t in lines)

    (steps / "07g_patterns" / "x_run" / "031-01_x_1d" / "discoveries" / "031-03_z.g2_new.md").write_text("x")
    def refuse(run, source, model=None):
        raise SystemExit(loop.SERVICE_REFUSED)
    monkeypatch.setattr(loop.run_brief, "write_brief", refuse)
    assert loop.brief_discoveries(args, steps, orch) is False
    assert "031-03" not in " ".join(loop.briefed("x_run", orch)) and "stop" in loop.turns("x_run", orch)[-1]


def test_a_boxed_run_s_turns_say_whether_the_idea_acts_in_the_box(tmp_path):
    """The operator, 2026-11-27 (common/target_box.md): visibility, not control. Nothing in a run without a box."""
    f = tmp_path / "003-01_a.md"
    f.write_text("---\nbrief: 003_b\nregime: falling\nside: long\n---\nIdea: a.\n")
    assert loop.box_field("a_run", f, tmp_path) == {}
    box = tmp_path / "orchestration" / "loop" / "a_run" / "target_box.json"
    box.parent.mkdir(parents=True)
    box.write_text(json.dumps({"regime": "falling calm", "side": "long"}))
    assert loop.box_field("a_run", f, tmp_path) == {"in_box": True}
    box.write_text(json.dumps({"regime": "rising calm", "side": "long"}))
    assert loop.box_field("a_run", f, tmp_path) == {"in_box": False}
    box.write_text(json.dumps({"regime": "falling calm", "side": "short"}))       # the idea bets long: outside
    assert loop.box_field("a_run", f, tmp_path) == {"in_box": False}


def test_a_boxed_run_takes_the_untested_ideas_that_name_its_box_exactly(tmp_path):
    """Next steps B13 and A12 (common/target_box.md): the untested ideas of other runs naming the box word for word,
    whose own side is known and is the box's (their `side:` line, else their brief's "only"), copied with `taken-from`,
    their brief too; once; nothing without a box."""
    def idea(run, iid, prof, brief="010_b", side=None):
        d = tmp_path / "02_ideation" / run / "ideas"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{iid}.md").write_text(f"---\nbrief: {brief}\n" + (f"regime: {prof}\n" if prof else "")
                                     + (f"side: {side}\n" if side else "") + f"---\nIdea: {iid}.\n")
    def brief(run, bid, side=None):
        d = tmp_path / "01_brief" / run / "briefs"
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{bid}.md").write_text("---\n" + (f"side: {side}\n" if side else "") + "---\nA theory.\n")
    brief("a_run", "010_b"); brief("a_run", "011_s", "short only")
    idea("a_run", "010-01_exact", "falling calm", side="long"); idea("a_run", "010-02_wider", "falling", side="long")
    idea("a_run", "010-03_none", None, side="long"); idea("a_run", "010-04_tested", "falling calm", side="long")
    idea("a_run", "010-05_unknown-side", "falling calm")            # no side line, a brief with none: unknown, not taken
    idea("a_run", "010-06_bets-short", "falling calm", side="short")  # in the box's regime, on the other side
    idea("a_run", "011-01_short", "calm falling", brief="011_s")    # written before the side line: its brief's "short only"
    idea("b_run", "010-01_exact", "falling calm", side="long")                      # the same id again: once, from a_run
    t = tmp_path / "orchestration" / "run_idea" / "a_run" / "table.json"
    t.parent.mkdir(parents=True)
    t.write_text(json.dumps([{"idea": "010-04_tested", "step5": "confirmed (+2.1)"}]))
    assert loop.take_box_ideas("new_run", tmp_path, tmp_path / "orchestration") == 0          # no box: nothing
    box = tmp_path / "orchestration" / "loop" / "new_run" / "target_box.json"
    box.parent.mkdir(parents=True)
    box.write_text(json.dumps({"regime": "falling calm", "side": "long"}))
    assert loop.take_box_ideas("new_run", tmp_path, tmp_path / "orchestration") == 1
    f = tmp_path / "02_ideation" / "new_run" / "ideas" / "010-01_exact.md"
    assert "taken-from: a_run" in f.read_text() and (tmp_path / "01_brief" / "new_run" / "briefs" / "010_b.md").exists()
    assert loop.box_field("new_run", f, tmp_path) == {"in_box": True, "taken_from": "a_run"}
    assert loop.take_box_ideas("new_run", tmp_path, tmp_path / "orchestration") == 0          # resumed: not again
    lines = [json.loads(l) for l in box.with_name("loop.jsonl").read_text().splitlines()]
    assert [(l["taken"], l["from"]) for l in lines] == [("010-01_exact", "a_run")]
    box.write_text(json.dumps({"regime": "falling calm", "side": "short"}))
    assert loop.take_box_ideas("new_run", tmp_path, tmp_path / "orchestration") == 2          # 010-06 and 011-01: short


def test_a_run_without_a_box_ignores_the_earlier_ideas_sides_file(tmp_path):
    """The sides file only acts in a boxed run (common/target_box.md): no box, no field, no idea taken."""
    (tmp_path / "common").mkdir()
    (tmp_path / "common" / "earlier_idea_sides.json").write_text(json.dumps({"ideas": {"003-01_a": {"side": "long"}}}))
    f = tmp_path / "003-01_a.md"
    f.write_text("---\nbrief: 003_b\nregime: falling calm\n---\nIdea: a.\n")
    assert loop.box_field("a_run", f, tmp_path) == {}
    assert loop.take_box_ideas("a_run", tmp_path, tmp_path) == 0
    box = tmp_path / "orchestration" / "loop" / "a_run" / "target_box.json"          # the same idea in a boxed run
    box.parent.mkdir(parents=True)
    box.write_text(json.dumps({"regime": "falling calm", "side": "long"}))
    assert loop.box_field("a_run", f, tmp_path) == {"in_box": True}


def leaders_case(tmp_path, monkeypatch, answers):
    """The leaders run (E35, runs/night_20261218/n1218_leaders_run.md, branch n1218_leaders_run): its components call was
    refused by the usage limit (exit 75) and the loop stopped; resumed later, it has no candidate and 8 open wishes.
    `answers`: the components step's (exit, summary) for each call in this resume; once a call answers, the unblocked
    idea is a candidate. Returns (the components calls, the ideas run, the lines written in this resume)."""
    run = "n1218_leaders_run"
    monkeypatch.setattr(loop, "ORCH", tmp_path)
    log_turn, turns, table_rows = loop.log_turn, loop.turns, loop.table_rows        # their default folder: tmp_path
    monkeypatch.setattr(loop, "log_turn", lambda r, e, root=tmp_path: log_turn(r, e, root))
    monkeypatch.setattr(loop, "turns", lambda r, root=tmp_path: turns(r, root))
    monkeypatch.setattr(loop, "table_rows", lambda r, root=tmp_path: table_rows(r, root))
    log = tmp_path / "loop" / run
    log.mkdir(parents=True)
    old = [{"at": "2026-12-18T03:37:17Z", "run": run, "components": "model call refused by the service: You've hit your 5-hour limit",
            "outcome": f"failed (exit {loop.SERVICE_REFUSED})", "spent_before": 3.42},
           {"at": "2026-12-18T03:37:17Z", "run": run, "stop": f"{loop.REFUSED} (the components step; resume the loop later)", "spent": 3.42}]
    (log / "loop.jsonl").write_text("".join(json.dumps(x) + "\n" for x in old))
    (tmp_path / "run_idea" / run).mkdir(parents=True)
    (tmp_path / "run_idea" / run / "table.json").write_text(json.dumps([{"idea": "133-03", "cost": 3.42}]))
    state = {"answered": False}
    calls, ran = [], []

    def components(args):
        code, summary = answers[len(calls)]
        calls.append(code)
        state["answered"] = state["answered"] or code == 0
        return code, summary

    def rank(r, exclude=()):
        return [{"idea": "133-01.b1", "status": "candidate", "path": str(tmp_path / "133-01.b1.md"), "score": 0.1,
                 "record": 0.2, "line": "7.b", "generation": 1}] if state["answered"] and not ran else []

    monkeypatch.setattr(loop, "call_components", components)
    monkeypatch.setattr(loop.wishes, "open_wishes", lambda runs, root=None: [] if state["answered"] else [(run, "p", "w", "t")])
    monkeypatch.setattr(loop.select_next, "rank", rank)
    monkeypatch.setattr(loop.select_next, "written_in", lambda r: [])
    monkeypatch.setattr(loop, "brief_discoveries", lambda args: True)
    monkeypatch.setattr(loop, "take_box_ideas", lambda r: None)
    monkeypatch.setattr(loop.corrections, "write", lambda r: {})
    monkeypatch.setattr(loop, "unfinished", lambda r, root=tmp_path: [])
    monkeypatch.setattr(loop, "spent", lambda r, root=tmp_path: 3.42)
    monkeypatch.setattr(loop, "write_queue", lambda r, ranking: None)
    monkeypatch.setattr(loop, "call_run_idea", lambda path, args, brief=None: ran.append(Path(path).stem) or (0, ["ok"]))
    monkeypatch.setattr(sys, "argv", ["loop.py", "--run", run, "--python", "py"])
    loop.main()
    new = turns(run, tmp_path)[len(old):]
    return calls, ran, new


def test_e35_a_refused_components_call_is_asked_again_once_and_the_unblocked_ideas_are_tested(tmp_path, monkeypatch):
    """E35: resumed after a refused components call, with no candidate and open wishes, the loop asks the components
    step again (once) instead of stopping "no candidate left"; it answers: the unblocked idea is tested."""
    calls, ran, new = leaders_case(tmp_path, monkeypatch, [(0, "1 built, 7 cannot build")])
    assert calls == [0] and ran == ["133-01.b1"]
    assert new[-1]["stop"] == "no candidate left"                  # the unblocked idea tested, then nothing left


def test_e35_refused_twice_stops_with_its_cause_never_no_candidate_left(tmp_path, monkeypatch):
    """The operator's condition (no loop hole): refused again, the loop stops with the cause, after one call."""
    calls, ran, new = leaders_case(tmp_path, monkeypatch, [(loop.SERVICE_REFUSED, "model call refused by the service: limit")] * 5)
    assert calls == [loop.SERVICE_REFUSED] and ran == []
    assert new[-1]["stop"].startswith(loop.REFUSED) and "limit" in new[-1]["stop"]


def test_e35_another_failure_stops_with_its_cause_after_one_call(tmp_path, monkeypatch):
    """A components call that fails otherwise (an error, not the service's refusal) is not asked again in the same run of
    the loop: it stops naming the failure, never "no candidate left", never a second call."""
    calls, ran, new = leaders_case(tmp_path, monkeypatch, [(1, "Traceback: an error")] * 5)
    assert calls == [1] and ran == []
    assert new[-1]["stop"].startswith("the components step did not answer") and "an error" in new[-1]["stop"]


def test_e35_the_states_of_the_rule(tmp_path, monkeypatch):
    """E35's states, for the record: no open wish (unchanged: nothing called, the loop's own stop); open wishes, the
    last call answered and no turn since (unchanged: "no candidate left"); open wishes, the last call did not answer and
    no turn since (asked again once; asked already in this call: the stop names the cause)."""
    root = tmp_path / "orchestration"
    monkeypatch.setattr(loop, "ORCH", root)
    args = type("A", (), {"run": "x_run"})()
    loop.log_turn("x_run", {"turn": 1, "idea": "a"}, root)
    loop.log_turn("x_run", {"components": "refused", "outcome": f"failed (exit {loop.SERVICE_REFUSED})"}, root)
    monkeypatch.setattr(loop.wishes, "open_wishes", lambda runs, root=None: [])
    assert not loop.components_due(args, "no candidate left") and loop.stop_for_components(args, "no candidate left") is None
    monkeypatch.setattr(loop.wishes, "open_wishes", lambda runs, root=None: [("x_run", "p", "w", "t")])
    assert loop.components_due(args, "no candidate left")
    assert not loop.components_due(args, "no candidate left", asked_here=True)
    assert loop.stop_for_components(args, "no candidate left").startswith("the components step did not answer")
    assert not loop.components_due(args, None) and loop.stop_for_components(args, None) is None   # candidates wait
    loop.log_turn("x_run", {"components": "0 built", "outcome": "ok"}, root)
    assert not loop.components_due(args, "no candidate left") and loop.stop_for_components(args, "no candidate left") is None

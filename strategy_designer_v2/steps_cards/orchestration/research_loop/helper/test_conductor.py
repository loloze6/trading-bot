"""Tests of the research loop's conductor (../card.md) on hand-made campaigns: temporary git repositories, fake loop
runs (branches with done marks), fake portfolio versions, a given direction's ranking."""
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conductor as C  # noqa: E402

T0 = datetime(2026, 12, 3, 8, 0, tzinfo=timezone.utc)
EXPECTED = C.STEPS / "runs" / "research_loop_build" / "dry_campaign_expected.jsonl"
EXPECTED_ALTERNATE = C.STEPS / "runs" / "loop_alternating_variety_build" / "dry_campaign_alternate_expected.jsonl"
LACKED = {"information": ["derivatives", "macro and other markets"], "source_of_return": ["carry", "relative value between assets"]}
KEPT = {"information": ["macro and other markets"], "source_of_return": ["relative value between assets"]}


def box(regime, side, ranked):
    return {"regime": regime, "side": side, "ranked": ranked}


RANKING = [box("rising agitated", "short", 18.89), box("choppy calm", "short", 14.31), box("rising calm", "short", 6.48),
           box("falling calm", "short", 2.09), box("choppy agitated", "short", 0.41), box("falling calm", "long", -2.3)]


class FakePortfolio:
    """The versions and their strategies, as `combine/portfolios` would give them."""

    def __init__(self):
        self.versions = {"v8": ["a", "b"]}
        self.current = "v8"

    def last(self):
        return self.current

    def keys(self, v):
        return sorted(self.versions.get(v, []))

    def candidates(self, v):
        return sorted(set(self.versions.get(v, [])) | set(getattr(self, "extra", {}).get(v, [])))

    def new(self, v, keys):
        self.versions[v], self.current = keys, v


def sh(root, *a):
    subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path):
    sh(tmp_path, "init", "-q", "-b", "work")
    sh(tmp_path, "config", "user.email", "t@t"); sh(tmp_path, "config", "user.name", "t")
    (tmp_path / "README").write_text("x\n")
    sh(tmp_path, "add", "-A"); sh(tmp_path, "commit", "-q", "-m", "base")
    return tmp_path


def commit_work(root):
    """The conductor session commits the journal on the working branch (it pushes it, in a real campaign)."""
    sh(root, "add", "-A")
    if subprocess.run(["git", "-C", str(root), "diff", "--cached", "--quiet"]).returncode:
        sh(root, "commit", "-q", "-m", "journal")


def clean(root):
    return subprocess.run(["git", "-C", str(root), "status", "--porcelain"], capture_output=True, text=True).stdout == ""


def finish(root, campaign, run, at, create=True):
    """A loop run's session: its branch, its done mark on it (conductor.py done), back to the working branch."""
    commit_work(root)
    if create:
        sh(root, "checkout", "-q", "-b", run)
    else:
        sh(root, "checkout", "-q", run)
    mark = C.done(root, campaign, run, at)                     # commits its done mark itself
    sh(root, "checkout", "-q", "work")


def open_branch(root, run):
    """A launched run's session pushed its branch (nothing finished yet)."""
    commit_work(root)
    sh(root, "branch", run)


def merge(root, campaign, run, at, pf, version=None, keys=None):
    """The conductor session's merge (night_merge stands in as git merge), then its record. The tree is clean before
    it, with no commit by hand: the conductor committed its own lines (night_merge refuses a dirty tree)."""
    assert clean(root)
    sh(root, "merge", "-q", "--no-edit", run)
    if version:
        pf.new(version, keys)
    return C.record(root, campaign, at, "merged", run=run, portfolio=pf)


def started(repo, pf, **kw):
    args = {"daily_budget": 200, "python": "/v/bin/python", "branch": "work", "portfolio": pf, **kw}
    return C.start(repo, "t_campaign", T0, **args)


def tick(repo, at, ranking=RANKING, pf=None):
    return C.tick(repo, "t_campaign", at, ranking=lambda: ranking, portfolio=pf, fetch=False,
                  lacking=lambda: ((pf.last() if pf else "v8"), LACKED, KEPT))


def kinds(repo):
    return [(l["kind"], l.get("run")) for l in C.journal(repo, "t_campaign")]


def test_free_slots_get_distinct_targets_from_the_ranking_above_zero(repo):
    pf = FakePortfolio()
    started(repo, pf)
    out = tick(repo, T0)
    launches = [a for a in out["actions"] if a["action"] == "launch"]
    assert [a["run"] for a in launches] == ["t_r01_run", "t_r02_run", "t_r03_run", "t_r04_run"]
    assert [a["target"] for a in launches] == ["rising agitated, short", "choppy calm, short", "rising calm, short",
                                               "falling calm, short"]
    assert out["state"]["free"] == 0 and out["state"]["spent_today"] == 120
    p = launches[0]["session_prompt"]
    assert '--target-box "rising agitated, short"' in p and "--budget 30" in p and "--data-use 2" in p
    assert "conductor.py done --campaign t_campaign --run t_r01_run" in p
    assert "/v/bin/pip install" in p


def test_a_free_slot_skips_the_boxes_held_slots_search_and_a_box_frees_at_its_merge(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=3)
    tick(repo, T0)                                                       # r01..r03 on the first three boxes
    for r in ("t_r01_run", "t_r02_run", "t_r03_run"):
        open_branch(repo, r)
    finish(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=2), create=False)
    out = tick(repo, T0 + timedelta(hours=3))
    assert [a["action"] for a in out["actions"]] == ["merge"]               # merges first, no launch in that tick
    merge(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=4), pf)
    out = tick(repo, T0 + timedelta(hours=4))
    assert [(a["run"], a["target"]) for a in out["actions"]] == [("t_r04_run", "choppy calm, short")]
    ranking = [box("rising agitated", "short", 9.0), box("rising calm", "short", 8.0), box("falling calm", "short", 7.0)]
    finish(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=5), create=False)
    tick(repo, T0 + timedelta(hours=6), ranking)
    merge(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=7), pf)
    out = tick(repo, T0 + timedelta(hours=7), ranking)                     # r01's box is free again at its merge
    assert [(a["run"], a["target"]) for a in out["actions"]] == [("t_r04_run", "choppy calm, short"),   # not recorded: again
                                                                 ("t_r05_run", "rising agitated, short")]


def test_no_box_left_with_money_leaves_the_slot_free(repo):
    pf = FakePortfolio()
    started(repo, pf)
    out = tick(repo, T0, ranking=[box("rising agitated", "short", 3.0), box("falling calm", "long", 0.0)])
    assert len(out["actions"]) == 1 and out["state"]["free"] == 3
    assert "no box left" in C.journal(repo, "t_campaign")[-1]["notes"][0]


def test_merges_one_at_a_time_in_the_order_they_finished(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=2)
    tick(repo, T0)
    finish(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=1))
    finish(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=2))
    out = tick(repo, T0 + timedelta(hours=3))
    assert [(a["action"], a["run"]) for a in out["actions"]] == [("merge", "t_r02_run")]
    assert out["actions"][0]["command"].endswith("night_merge.py t_r02_run --python /v/bin/python")
    again = tick(repo, T0 + timedelta(hours=3, minutes=5))                 # not recorded yet: printed again, not twice
    assert again["actions"] == out["actions"]
    assert sum(1 for k, r in kinds(repo) if k == "merge") == 1
    merge(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=4), pf)
    out = tick(repo, T0 + timedelta(hours=4))
    assert [(a["action"], a["run"]) for a in out["actions"]] == [("merge", "t_r01_run")]


def test_the_day_s_budget_pauses_launches_until_the_next_utc_day(repo):
    pf = FakePortfolio()
    started(repo, pf, daily_budget=70)
    out = tick(repo, T0)
    assert len(out["actions"]) == 2 and out["state"]["spent_today"] == 60  # 30 + 30 within 70; a third would be 90
    for r in ("t_r01_run", "t_r02_run"):
        C.record(repo, "t_campaign", T0, "launched", run=r)
    assert tick(repo, T0 + timedelta(hours=1))["actions"] == []
    assert sum(1 for k, _ in kinds(repo) if k == "pause") == 1              # said once that day
    out = tick(repo, T0 + timedelta(days=1))                               # the next UTC day: the two other slots
    assert [a["run"] for a in out["actions"]] == ["t_r03_run", "t_r04_run"] and out["state"]["spent_today"] == 60


def test_the_stop_count_stops_launches_reports_once_and_merges_go_on(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=3, stop_count=2)
    tick(repo, T0)
    for i, r in enumerate(("t_r01_run", "t_r02_run", "t_r03_run")):
        finish(repo, "t_campaign", r, T0 + timedelta(hours=1, minutes=i))
    tick(repo, T0 + timedelta(hours=2))
    m = merge(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=2), pf, "v9", ["a", "b"])   # a version, same strategies
    assert m["changed"] is False
    tick(repo, T0 + timedelta(hours=3))
    merge(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=3), pf)
    out = tick(repo, T0 + timedelta(hours=4))
    assert out["state"]["stopped"] and [a["action"] for a in out["actions"]] == ["report", "merge"]
    assert "2 merges in a row" in out["actions"][0]["why"]
    C.record(repo, "t_campaign", T0 + timedelta(hours=4), "reported")
    merge(repo, "t_campaign", "t_r03_run", T0 + timedelta(hours=5), pf)
    out = tick(repo, T0 + timedelta(hours=5))
    assert out["actions"] == [] and out["state"]["held"] == []             # nothing launched after a stop
    assert sum(1 for k, _ in kinds(repo) if k == "stop") == 1


def test_a_merge_that_changes_the_strategies_restarts_the_count(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=2, stop_count=2)
    tick(repo, T0)
    finish(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=1))
    finish(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=1, minutes=1))
    tick(repo, T0 + timedelta(hours=2))
    merge(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=2), pf)
    tick(repo, T0 + timedelta(hours=3))
    m = merge(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=3), pf, "v9", ["a", "c"])
    assert m["changed"] and m["added"] == ["c"] and m["removed"] == ["b"]
    out = tick(repo, T0 + timedelta(hours=4))
    assert not out["state"]["stopped"] and out["state"]["streak"] == 0


def test_a_run_started_by_hand_is_ignored(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=1)
    finish(repo, "t_campaign", "hand_run", T0)                             # a done mark, even in the campaign's folder
    commit_work(repo)
    sh(repo, "merge", "-q", "--no-edit", "hand_run")                       # and merged by hand into the working branch
    out = tick(repo, T0 + timedelta(hours=1))
    assert [(a["action"], a["run"]) for a in out["actions"]] == [("launch", "t_r01_run")]
    assert "hand_run" not in json.dumps(C.journal(repo, "t_campaign"))
    with pytest.raises(SystemExit):
        C.record(repo, "t_campaign", T0, "merged", run="hand_run", portfolio=pf)


def test_a_restart_after_a_dead_conductor_loses_nothing_and_does_nothing_twice(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=2)
    out = tick(repo, T0)                                                   # the session died before recording anything
    open_branch(repo, "t_r01_run")                                         # r01's session had started and pushed
    again = tick(repo, T0 + timedelta(hours=1))
    assert [(a["action"], a["run"]) for a in again["actions"]] == [("launch", "t_r02_run")]
    assert again["actions"][0] == out["actions"][1]                          # identical: same run, same target
    j = C.journal(repo, "t_campaign")
    assert [l.get("found") for l in j if l["kind"] == "launched"] == ["its branch exists"]
    assert sum(1 for l in j if l["kind"] == "launch") == 2
    C.record(repo, "t_campaign", T0 + timedelta(hours=1), "launched", run="t_r02_run", session="s2")
    open_branch(repo, "t_r02_run")
    finish(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=2), create=False)
    m1 = tick(repo, T0 + timedelta(hours=3))                               # merge decided; the session dies mid-merge
    commit_work(repo)
    sh(repo, "merge", "-q", "--no-edit", "t_r01_run")
    m2 = tick(repo, T0 + timedelta(hours=4))
    assert m1["actions"] == m2["actions"] and sum(1 for k, _ in kinds(repo) if k == "merge") == 1


def test_a_failed_merge_stops_merges_and_launches_until_resume(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=2)
    tick(repo, T0)
    finish(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=1))
    finish(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=1, minutes=1))
    tick(repo, T0 + timedelta(hours=2))
    C.record(repo, "t_campaign", T0 + timedelta(hours=2), "failed", run="t_r01_run", why="register rebuilt: exit 1")
    out = tick(repo, T0 + timedelta(hours=3))
    assert [a["action"] for a in out["actions"]] == ["report"] and "t_r01_run failed" in out["actions"][0]["why"]
    C.record(repo, "t_campaign", T0 + timedelta(hours=3), "reported")
    C.append(repo, "t_campaign", T0 + timedelta(hours=4), "resume")
    out = tick(repo, T0 + timedelta(hours=4))
    assert [(a["action"], a["run"]) for a in out["actions"]] == [("merge", "t_r01_run")]


def test_start_needs_the_daily_budget_and_sets_the_parameters_once(repo):
    pf = FakePortfolio()
    with pytest.raises(SystemExit):
        C.start(repo, "t_campaign", T0, None, "/v/bin/python", portfolio=pf)
    c = started(repo, pf)
    assert (c["slots"], c["run_budget"], c["stop_count"]) == (4, 30.0, 4)
    with pytest.raises(SystemExit):
        started(repo, pf)
    with pytest.raises(SystemExit):
        C.start(repo, "bad", T0, 100, "/v/bin/python", portfolio=pf)


def dry_campaign(repo, variety="off"):
    """The proof's fixed input (runs/RESEARCH_LOOP_BUILD_RUN.md): a campaign of 2 slots, 30 USD per run, 100 USD a day,
    stop count 2, on a scripted history of fake runs; returns its journal's text. With `variety` "alternate", the same
    history (runs/LOOP_ALTERNATING_VARIETY_BUILD_RUN.md)."""
    pf = FakePortfolio()
    h = lambda n: T0 + timedelta(hours=n)
    started(repo, pf, slots=2, daily_budget=100, stop_count=2, **({"variety": variety} if variety != "off" else {}))
    tick(repo, h(0), pf=pf)                                                       # r01, r02 decided
    C.record(repo, "t_campaign", h(0), "launched", run="t_r01_run", session="s1"); open_branch(repo, "t_r01_run")
    C.record(repo, "t_campaign", h(0), "launched", run="t_r02_run", session="s2"); open_branch(repo, "t_r02_run")
    tick(repo, h(1), pf=pf)                                                       # nothing due
    finish(repo, "t_campaign", "t_r02_run", h(3), create=False)
    tick(repo, h(4), pf=pf)                                                       # merge r02
    merge(repo, "t_campaign", "t_r02_run", h(5), pf, "v9", ["a", "b", "c"])          # the strategies changed
    later = [box("choppy calm", "short", 9.0), box("rising agitated", "short", 8.0)]
    tick(repo, h(5), later, pf)                                                # r03 on choppy calm (r01 holds rising agitated)
    C.record(repo, "t_campaign", h(5), "launched", run="t_r03_run", session="s3"); open_branch(repo, "t_r03_run")
    finish(repo, "t_campaign", "t_r01_run", h(6), create=False)
    tick(repo, h(7), later, pf)                                                # merge r01
    merge(repo, "t_campaign", "t_r01_run", h(8), pf)                       # unchanged (1)
    tick(repo, h(8), later, pf)                                                # r04: rising agitated; 120 > 100: paused
    tick(repo, h(17), later, pf)                                               # the next day: r04 on rising agitated
    C.record(repo, "t_campaign", h(17), "launched", run="t_r04_run", session="s4"); open_branch(repo, "t_r04_run")
    finish(repo, "t_campaign", "t_r03_run", h(18), create=False)
    tick(repo, h(19), later, pf)
    merge(repo, "t_campaign", "t_r03_run", h(20), pf, "v10", ["a", "b", "c"])        # a version, same strategies (2)
    tick(repo, h(20), later, pf)                                               # stop: report
    C.record(repo, "t_campaign", h(20), "reported")
    finish(repo, "t_campaign", "t_r04_run", h(22), create=False)
    tick(repo, h(23), later, pf)                                               # merges go on after a stop
    merge(repo, "t_campaign", "t_r04_run", h(24), pf)
    tick(repo, h(24), later, pf)                                               # ended: nothing held, nothing due
    return (C.campaign_dir(repo, "t_campaign") / "journal.jsonl").read_text()


def test_the_dry_campaign_gives_the_expected_journal(repo):
    assert dry_campaign(repo) == EXPECTED.read_text()


def test_every_subcommand_commits_what_it_wrote_so_the_merge_finds_a_clean_tree(repo):
    """night20261203: tick wrote its journal line and night_merge then refused the dirty tree. The rule: whoever writes
    the journal commits it, at once (start, tick, record, done, stop, resume); only the campaign's folder."""
    pf = FakePortfolio()
    started(repo, pf, slots=1)
    assert clean(repo)
    (repo / "other.txt").write_text("not the conductor's\n")
    sh(repo, "add", "other.txt")
    tick(repo, T0)
    staged = subprocess.run(["git", "-C", str(repo), "diff", "--cached", "--name-only"], capture_output=True, text=True).stdout
    assert staged.split() == ["other.txt"], "only the campaign's folder is committed"
    sh(repo, "commit", "-q", "-m", "other")
    C.record(repo, "t_campaign", T0, "launched", run="t_r01_run", session="s1")
    assert clean(repo)
    msgs = subprocess.run(["git", "-C", str(repo), "log", "--format=%s"], capture_output=True, text=True).stdout.split("\n")
    assert msgs[:4] == ["research_loop: t, t_r01_run launched", "other", "research_loop: t, tick", "research_loop: t, start"]
    finish(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=1))
    tick(repo, T0 + timedelta(hours=2))
    assert clean(repo)                                               # the merge it prints can run


def merge_approved(root, campaign, branch, at, pf, version=None, keys=None):
    """The conductor session's merge of an approved branch (night_merge stands in as git merge), then its record."""
    assert clean(root)
    sh(root, "merge", "-q", "--no-edit", branch)
    if version:
        pf.new(version, keys)
    return C.record(root, campaign, at, "merged", branch=branch, portfolio=pf)


def test_an_approved_branch_is_merged_after_the_finished_runs_and_never_counts_in_the_stop_rule(repo):
    """The operator approved (2026-12-04): a branch the operator approved is merged by the conductor between two run
    merges, through night_merge, like a finished run; runs first, then approved branches in approval order."""
    pf = FakePortfolio()
    started(repo, pf, slots=2, stop_count=2)
    tick(repo, T0)
    for r in ("t_r01_run", "t_r02_run"):
        C.record(repo, "t_campaign", T0, "launched", run=r)
    commit_work(repo)
    for b in ("fix_b", "fix_a"):                                           # two fixes, approved in this order
        sh(repo, "checkout", "-q", "-b", b); (repo / f"{b}.txt").write_text("x\n"); sh(repo, "add", "-A")
        sh(repo, "commit", "-q", "-m", b); sh(repo, "checkout", "-q", "work")
        line = C.approve(repo, "t_campaign", T0 + timedelta(minutes=5), b, "the operator's go on the fix")
        assert line["kind"] == "approve" and line["by"] == "the operator" and line["branch"] == b
    finish(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=1))
    out = tick(repo, T0 + timedelta(hours=2))
    assert [(a["action"], a.get("run")) for a in out["actions"]] == [("merge", "t_r01_run")]       # the run first
    assert out["state"]["approved"] == ["fix_b", "fix_a"]
    merge(repo, "t_campaign", "t_r01_run", T0 + timedelta(hours=2), pf)                            # unchanged: streak 1
    out = tick(repo, T0 + timedelta(hours=3))
    assert out["actions"] == [{"action": "merge", "branch": "fix_b", "approved": True,
                               "command": C.merge_command(C.params(repo, "t_campaign"), "fix_b")}]   # no launch with it
    assert tick(repo, T0 + timedelta(hours=3, minutes=1))["actions"] == out["actions"]             # printed again, once
    assert sum(1 for l in C.journal(repo, "t_campaign") if l["kind"] == "merge" and l.get("approved")) == 1
    m = merge_approved(repo, "t_campaign", "fix_b", T0 + timedelta(hours=3), pf, "v9", ["a", "b", "z"])
    assert m["approved"] and m["changed"]
    out = tick(repo, T0 + timedelta(hours=4))
    assert out["state"]["streak"] == 1                                     # neither counted nor reset: not a run
    assert [(a["action"], a["branch"]) for a in out["actions"]] == [("merge", "fix_a")]
    merge_approved(repo, "t_campaign", "fix_a", T0 + timedelta(hours=4), pf)
    finish(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=5))
    tick(repo, T0 + timedelta(hours=5))
    m = merge(repo, "t_campaign", "t_r02_run", T0 + timedelta(hours=6), pf)
    assert m["changed"] is False and m["version"] == "v9"                  # compared with the approved merge's version
    out = tick(repo, T0 + timedelta(hours=6))
    assert out["state"]["stopped"] and "2 merges in a row" in out["actions"][0]["why"]
    assert C.status(repo, "t_campaign", T0)["approved"] == [{"branch": "fix_b", "life": "merged"},
                                                           {"branch": "fix_a", "life": "merged"}]


def test_a_failed_approved_merge_stops_the_campaign_until_resume(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=1)
    C.approve(repo, "t_campaign", T0, "fix_a", "the operator's go")
    out = tick(repo, T0)
    assert [a["action"] for a in out["actions"]] == ["merge"]              # no launch beside a due merge
    C.record(repo, "t_campaign", T0, "failed", branch="fix_a", why="night_merge: a conflict no rule covers")
    out = tick(repo, T0 + timedelta(hours=1))
    assert out["state"]["stopped"] and [a["action"] for a in out["actions"]] == ["report"]
    assert "the merge of fix_a failed" in out["actions"][0]["why"]
    C.record(repo, "t_campaign", T0, "reported")
    C.append(repo, "t_campaign", T0 + timedelta(hours=2), "resume"); C.commit(repo, "t_campaign", "resume")
    out = tick(repo, T0 + timedelta(hours=2))
    assert [(a["action"], a["branch"]) for a in out["actions"]] == [("merge", "fix_a")]
    with pytest.raises(SystemExit):
        C.record(repo, "t_campaign", T0, "merged", branch="not_approved", portfolio=pf)
    with pytest.raises(SystemExit):
        C.approve(repo, "t_campaign", T0, "fix_b", "")                    # the operator's go in words


def test_a_loop_run_session_runs_its_loop_as_a_tracked_task_and_restarts_it_until_the_stop_line():
    """r09 (2026-12-04): a detached loop died with each restart of an idle container. The loop and the records' push are
    tracked background tasks (2 hours at most), never detached; when the loop task ends with no stop line, the session
    records a restart and starts loop.py again, and stops the run as stalled when the restart says so."""
    c = {"python": "/v/bin/python", "branch": "work", "campaign": "t_campaign"}
    p = C.session_prompt(c, "t_r01_run", "rising calm, short", 30.0)
    assert "TRACKED background task" in p and "run_in_background and timeout 7200000" in p
    assert "Never detach (no nohup, setsid or &)" in p and "send_later" not in p
    assert "3. The records task (tracked): while true; do sleep 1200;" in p
    assert "4. The loop task (tracked)" in p and "run_brief.py --run t_r01_run" in p
    assert "orchestration/loop/t_r01_run/loop.jsonl has a line with \"stop\"" in p
    assert "conductor.py restart --campaign t_campaign --run t_r01_run" in p
    assert "loop.py --run t_r01_run --python /v/bin/python --budget 30" in p
    assert "done --campaign t_campaign --run t_r01_run --stalled" in p
    assert p.index("restart --campaign") < p.index("loop.py --run") < p.index("--stalled") < p.index("Then stop.")


# --- a run that stalls stops (the operator, 2026-12-04) -----------------------------------------------------------------

def write_run(root, run, rows, journal_lines):
    t = root / C.SC / "orchestration" / "run_idea" / run / "table.json"
    t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(json.dumps([{"idea": f"i{n}", "finished_at": f"2026-12-04T0{n}:00:00Z"} for n in range(rows)]))
    j = root / C.SC / "orchestration" / "loop" / run / "loop.jsonl"
    j.parent.mkdir(parents=True, exist_ok=True)
    j.write_text("".join(json.dumps(l) + "\n" for l in journal_lines))


def test_three_restarts_in_a_row_without_a_new_finished_idea_stall_the_run(repo):
    run = "t_r01_run"
    write_run(repo, run, 0, [])
    out = [C.restart(repo, "t_campaign", run, T0 + timedelta(minutes=20 * i)) for i in range(1)]
    assert out[-1] == {"run": run, "restarts": 1, "stall": True, "stalls_in_a_row": 1, "stalled": False}
    write_run(repo, run, 1, [])                                 # an idea finished: the next restart is no stall
    assert C.restart(repo, "t_campaign", run, T0 + timedelta(hours=1))["stall"] is False
    got = [C.restart(repo, "t_campaign", run, T0 + timedelta(hours=2 + i)) for i in range(3)]
    assert [g["stalls_in_a_row"] for g in got] == [1, 2, 3] and [g["stalled"] for g in got] == [False, False, True]
    st = subprocess.run(["git", "-C", str(repo), "status", "--porcelain"], capture_output=True, text=True).stdout
    assert "restarts" not in st                                 # each restart commits its record (rule 10)


def test_done_stalled_marks_the_run_and_reads_the_spend_from_the_loop_s_journal(repo):
    write_run(repo, "t_r01_run", 2, [{"turn": 1, "idea": "i0", "spent_before": 3.5},
                                     {"idea": "i1", "resumed": "x", "spent_before": 14.41}])
    m = C.done(repo, "t_campaign", "t_r01_run", T0, stalled=True)
    assert m["stalled"] is True and m["stop"] is None and m["spent"] == 14.41
    write_run(repo, "t_r02_run", 1, [{"turn": 1, "idea": "i0", "spent_before": 1.0}, {"stop": "budget", "spent": 30.2}])
    m = C.done(repo, "t_campaign", "t_r02_run", T0)
    assert "stalled" not in m and m["stop"] == "budget" and m["spent"] == 30.2


def test_a_stalled_run_is_merged_like_a_finished_one_and_reported_once(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=1)
    t = tick(repo, T0, pf=pf)
    run = t["actions"][0]["run"]
    C.record(repo, "t_campaign", T0, "launched", run=run)
    commit_work(repo)
    sh(repo, "checkout", "-q", "-b", run)
    C.done(repo, "t_campaign", run, T0 + timedelta(hours=3), stalled=True)
    sh(repo, "checkout", "-q", "work")
    t = tick(repo, T0 + timedelta(hours=4), pf=pf)
    acts = [(a["action"], a.get("run")) for a in t["actions"]]
    assert acts == [("report", run), ("merge", run)] and t["state"]["stalled"] == [run]
    assert "stalled" in t["actions"][0]["why"]
    C.record(repo, "t_campaign", T0 + timedelta(hours=4), "reported", run=run)
    assert C.stopped(C.journal(repo, "t_campaign")) == (False, None, False)     # a run's report is not a stop's
    assert [r for r in C.status(repo, "t_campaign", T0, portfolio=pf)["runs"] if r["run"] == run][0]["stalled"] is True
    merge(repo, "t_campaign", run, T0 + timedelta(hours=5), pf)
    t = tick(repo, T0 + timedelta(hours=6), pf=pf)
    assert all(a.get("run") != run for a in t["actions"])       # merged and told: nothing more about it


# --- rule 12: variety and normal runs in turn (topic 61; the operator, 2026-12-04) --------------------------------------

def test_the_dry_campaign_with_alternate_variety_gives_the_expected_journal(repo):
    assert dry_campaign(repo, "alternate") == EXPECTED_ALTERNATE.read_text()


def test_variety_off_is_the_default_and_leaves_the_parameters_and_launch_lines_as_before(repo):
    pf = FakePortfolio()
    c = started(repo, pf)
    assert "variety" not in c
    tick(repo, T0, pf=pf)
    launches = [l for l in C.journal(repo, "t_campaign") if l["kind"] == "launch"]
    assert launches and all(not {"variant", "lacked", "kept", "lacking_from"} & set(l) for l in launches)
    with pytest.raises(SystemExit):
        C.start(repo, "u_campaign", T0, 100, "/v/bin/python", branch="work", portfolio=pf, variety="sometimes")


def test_alternate_launches_variety_on_odd_launches_with_the_kinds_lacked_in_its_prompt(repo):
    pf = FakePortfolio()
    c = started(repo, pf, slots=4, variety="alternate")
    assert c["variety"] == "alternate"
    out = tick(repo, T0, pf=pf)
    launches = [l for l in C.journal(repo, "t_campaign") if l["kind"] == "launch"]
    assert [l["variant"] for l in launches] == ["variety", "normal", "variety", "normal"]
    assert [l.get("kept") for l in launches] == [KEPT, None, KEPT, None]
    assert [l.get("lacked") for l in launches] == [LACKED, None, LACKED, None]
    assert launches[0]["lacking_from"] == "v8"
    p = [a["session_prompt"] for a in out["actions"]]
    part = "lacking information: macro and other markets; lacking source: relative value between assets"
    assert f'--target-box "rising agitated, short; {part}" --theme "The run\'s target box: rising agitated, short."' in p[0]
    assert "lacking" not in p[1] and part in p[2] and "lacking" not in p[3]
    again = tick(repo, T0 + timedelta(minutes=5), pf=pf)          # rule 8: printed again, with the same kinds
    assert [a["session_prompt"] for a in again["actions"]] == p


def test_a_variety_run_with_nothing_kept_gets_the_normal_prompt(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=1, variety="alternate")
    none = {"information": [], "source_of_return": []}
    out = C.tick(repo, "t_campaign", T0, ranking=lambda: RANKING, portfolio=pf, fetch=False, lacking=lambda: ("v8", LACKED, none))
    line = [l for l in C.journal(repo, "t_campaign") if l["kind"] == "launch"][0]
    assert line["variant"] == "variety" and line["kept"] == none and line["lacked"] == LACKED
    assert out["actions"][0]["session_prompt"] == C.session_prompt(C.params(repo, "t_campaign"), "t_r01_run",
                                                                    "rising agitated, short", 30.0)


def test_status_reads_runs_candidates_admissions_and_changes_per_variant(repo):
    pf = FakePortfolio()
    started(repo, pf, slots=2, variety="alternate")
    h = lambda n: T0 + timedelta(hours=n)
    tick(repo, h(0), pf=pf)
    for r in ("t_r01_run", "t_r02_run"):
        C.record(repo, "t_campaign", h(0), "launched", run=r); open_branch(repo, r)
    finish(repo, "t_campaign", "t_r01_run", h(1), create=False)
    tick(repo, h(2), pf=pf)
    pf.extra = {"v9": ["t_r01_run__x1_1d"]}
    merge(repo, "t_campaign", "t_r01_run", h(3), pf, "v9", ["a", "b", "t_r01_run__x2_1d"])   # 2 candidates, 1 admitted
    finish(repo, "t_campaign", "t_r02_run", h(4), create=False)
    tick(repo, h(5), pf=pf)
    merge(repo, "t_campaign", "t_r02_run", h(6), pf)                                          # no candidate
    s = C.status(repo, "t_campaign", h(7), portfolio=pf)
    v, n = s["variants"]["variety"], s["variants"]["normal"]
    assert s["variants"]["version"] == "v9"
    assert (v["runs"], v["merged"], v["candidates"], v["admitted"], v["merges_that_changed"], v["strategies_added"]) == (1, 1, 2, 1, 1, 1)
    assert (n["runs"], n["merged"], n["candidates"], n["admitted"], n["merges_that_changed"]) == (1, 1, 0, 0, 0)
    assert v["admitted_keys"] == ["t_r01_run__x2_1d"] and v["launched_from"] == n["launched_from"] == "2026-12-03"
    assert [r["variant"] for r in s["runs"]] == ["variety", "normal"]

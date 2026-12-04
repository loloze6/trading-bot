"""research_loop's conductor (card: ../card.md; topic 60): decides and records what is due now in a campaign, from
its files only. It starts no session and merges nothing: the conductor session executes what `tick` prints.

  VENV_PYTHON orchestration/research_loop/helper/conductor.py start  --campaign NAME_campaign --daily-budget USD --python VENV_PYTHON
                                                              [--slots 4] [--run-budget 30] [--stop-count N] [--branch BRANCH]
                                                              [--variety off|alternate]
  VENV_PYTHON orchestration/research_loop/helper/conductor.py tick   --campaign NAME_campaign
  VENV_PYTHON orchestration/research_loop/helper/conductor.py record --campaign NAME_campaign [--run RUN | --branch B] (launched [--session ID] | merged | failed --why TEXT | reported)
  VENV_PYTHON orchestration/research_loop/helper/conductor.py approve --campaign NAME_campaign --branch B --why TEXT
  VENV_PYTHON orchestration/research_loop/helper/conductor.py done   --campaign NAME_campaign --run RUN [--stalled]
  VENV_PYTHON orchestration/research_loop/helper/conductor.py restart --campaign NAME_campaign --run RUN
  VENV_PYTHON orchestration/research_loop/helper/conductor.py status --campaign NAME_campaign
  VENV_PYTHON orchestration/research_loop/helper/conductor.py stop   --campaign NAME_campaign [--why TEXT]
  VENV_PYTHON orchestration/research_loop/helper/conductor.py resume --campaign NAME_campaign

The state is the campaign's journal on the working branch, each loop run's branch and done mark, the last portfolio
version, and the direction's ranking (common/direction.md). Why this cannot leak: it reads finished records and git's
refs; no bar of any data is read.
"""
import argparse, json, re, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
FUNC = HERE.parent
STEPS = FUNC.parents[1]
ROOT = STEPS.parents[1]
SC = "strategy_designer_v2/steps_cards"
FUNC_REL = f"{SC}/orchestration/research_loop"
sys.path.insert(0, str(STEPS / "common"))
from lib import write_atomic  # noqa: E402

DEFAULTS = {"slots": 4, "run_budget": 30.0, "variety": "off"}
VARIETY = ("off", "alternate")


# --- time, files, git ------------------------------------------------------------------------------------------------

def stamp(now):
    return now.strftime("%Y-%m-%dT%H:%M:%SZ")


def campaign_dir(root, campaign):
    return Path(root) / FUNC_REL / campaign


def params(root, campaign):
    f = campaign_dir(root, campaign) / "campaign.json"
    if not f.exists():
        sys.exit(f"{campaign}: no such campaign (start it first)")
    return json.loads(f.read_text())


def journal(root, campaign):
    f = campaign_dir(root, campaign) / "journal.jsonl"
    return [json.loads(l) for l in f.read_text().splitlines() if l.strip()] if f.exists() else []


def append(root, campaign, now, kind, **fields):
    line = {"at": stamp(now), "kind": kind, **fields}
    with open(campaign_dir(root, campaign) / "journal.jsonl", "a") as f:
        f.write(json.dumps(line) + "\n")
    return line


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)


def commit(root, campaign, what):
    """What a subcommand wrote in the campaign's folder, committed at once on the branch checked out (the card's rule
    10: whoever writes the journal commits it), so the action that follows starts from a clean tree (`night_merge`
    refuses a dirty one: night20261203). Only the campaign's folder is committed; nothing is pushed."""
    d = campaign_dir(root, campaign)
    git(root, "add", "-A", "--", str(d))
    if git(root, "diff", "--cached", "--quiet", "--", str(d)).returncode:
        git(root, "commit", "-q", "-m", f"research_loop: {campaign[:-len('_campaign')]}, {what}", "--", str(d))


def has_origin(root):
    return "origin" in git(root, "remote").stdout.split()


def branch_ref(root, branch):
    """The branch as git knows it: origin's copy first (the session pushed it), else a local branch; None when neither."""
    for ref in (f"origin/{branch}", branch):
        if git(root, "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}").returncode == 0:
            return ref
    return None


def show(root, ref, path):
    r = git(root, "show", f"{ref}:{path}")
    return r.stdout if r.returncode == 0 else None


def last_commit(root, ref):
    return git(root, "log", "-1", "--format=%cI", ref).stdout.strip() or None


# --- what the conductor reads besides git (injected in the tests) -------------------------------------------------------

class Portfolio:
    """The last portfolio version and its strategies (combine/portfolios/<v>/portfolio.json, `books`)."""

    def __init__(self, root=ROOT):
        sys.path.insert(0, str(Path(root) / SC / "orchestration" / "combine" / "helper"))
        import update
        self.update = update

    def last(self):
        return self.update.last_list()[0]

    def keys(self, v):
        f = self.update.PORTFOLIOS / str(v) / "portfolio.json"
        return sorted(b["key"] for b in json.loads(f.read_text()).get("books", [])) if v and f.exists() else []

    def candidates(self, v):
        f = self.update.PORTFOLIOS / str(v) / "portfolio.json"
        return sorted(json.loads(f.read_text()).get("candidates", [])) if v and f.exists() else []


def portfolio_lacking(root=ROOT):
    """The kinds the version in force lacks (common/direction.md, "A variety run"): (its version, the kinds lacked,
    the kinds kept: those the workflow's data can provide), each {question: [values]}."""
    import target_box
    v = Portfolio(root).last()
    lacked = target_box.lacking_kinds(v)
    return v, lacked, target_box.kept_kinds(lacked, target_box.available_information()[0])


def direction_ranking(root=ROOT):
    """The direction's ranking of the last version (common/direction.md; target_box.ranked_boxes): rows with regime,
    side, ranked, or None when the last version has no analysis."""
    import target_box
    return target_box.ranked_boxes()[0]


# --- the state, from the journal and the branches ---------------------------------------------------------------------

def runs_of(lines):
    """{run: its life in the journal}, in the order of the launch decisions."""
    runs = {}
    for l in lines:
        r, k = l.get("run"), l["kind"]
        if k == "launch":
            runs[r] = {"run": r, "branch": l["branch"], "target": l["target"], "budget": l["budget"],
                       "day": l["at"][:10], "launched": False, "merge": False, "merged": False, "merge_failed": False,
                       **{k: l[k] for k in ("variant", "kept") if k in l}}
        elif r in runs and k == "launched":
            runs[r]["launched"] = True
        elif r in runs and k == "merge":
            runs[r]["merge"] = True
        elif r in runs and k == "merged":
            runs[r]["merged"], runs[r]["merge_failed"] = True, False
        elif r in runs and k == "failed" and l.get("of") == "merge":
            runs[r]["merge_failed"] = True
        elif k == "resume":                       # the operator fixed the cause: the failed merge is due again
            for x in runs.values():
                x["merge_failed"] = False
    return runs


def approved_of(lines):
    """{branch: its life in the journal}, in approval order: the branches the operator approved (an `approve` line) for
    the conductor to merge between two run merges (card, "An approved branch"). An approval is pending until a
    `merged` line of that branch follows it."""
    out = {}
    for l in lines:
        b, k = l.get("branch"), l["kind"]
        if k == "approve" and (b not in out or out[b]["merged"]):
            out.pop(b, None)
            out[b] = {"branch": b, "at": l["at"], "merge": False, "merged": False, "merge_failed": False}
        elif b in out and l.get("approved") and k == "merge":
            out[b]["merge"] = True
        elif b in out and l.get("approved") and k == "merged":
            out[b]["merged"], out[b]["merge_failed"] = True, False
        elif b in out and l.get("approved") and k == "failed":
            out[b]["merge_failed"] = True
        elif k == "resume":                       # the operator fixed the cause: the failed merge is due again
            for x in out.values():
                x["merge_failed"] = False
    return out


def stopped(lines):
    """(whether the campaign is stopped, why, whether that stop is reported): the last stop not followed by a resume."""
    st, why, reported = False, None, False
    for l in lines:
        if l["kind"] == "stop":
            st, why, reported = True, l["why"], False
        elif l["kind"] == "resume":
            st, why, reported = False, None, False
        elif l["kind"] == "reported" and not l.get("run"):     # a run's report (a stalled run) is not the stop's
            reported = True
    return st, why, reported


def streak(lines):
    """The merges in a row, since the start or the last resume, that did not change the portfolio's strategies."""
    n = 0
    for l in lines:
        if l["kind"] in ("start", "resume"):
            n = 0
        elif l["kind"] == "merged" and not l.get("approved"):     # an approved branch is not a run: never counted
            n = 0 if l["changed"] else n + 1
    return n


def last_strategies_version(lines):
    """The version whose strategies the next merge is compared with: the last merge's, else the start's."""
    v = None
    for l in lines:
        if l["kind"] in ("start", "merged"):
            v = l["version"]
    return v


def done_mark(root, campaign, run):
    """A loop run's done mark, read on its branch only (the run's session writes it there): its content, or None."""
    ref = branch_ref(root, run)
    text = show(root, ref, f"{FUNC_REL}/{campaign}/done/{run}.json") if ref else None
    return json.loads(text) if text else None


def run_name(campaign, n):
    return f"{campaign[:-len('_campaign')]}_r{n:02d}_run"


# --- the prompts and commands an action carries ------------------------------------------------------------------------

def venv_dir(python):
    p = Path(python)
    return str(p.parent.parent) if p.parent.name == "bin" else str(p.parent)


def session_prompt(c, run, box, budget, kept=None):
    """A loop run's session prompt (card, "A loop run's session prompt"). The loop runs as a tracked background task of
    the session (the Bash tool's run_in_background, 2 hours at most), never detached: the session is notified when it
    ends and is not idle while it runs (r09, 2026-12-04: an idle container restarted about every 20 minutes and killed a
    detached loop). When the task ends without the loop's stop line, the session records a restart (`conductor.py
    restart`, which counts the stalls) and starts `loop.py` again (it resumes from the run's files); after 3 stalls in a
    row it stops the run (`done --stalled`). A variety run's direction also names the kinds kept at its launch
    (common/direction.md, "A variety run")."""
    py, vd, wb, cp = c["python"], venv_dir(c["python"]), c["branch"], c["campaign"]
    direction = box                               # --target-box's value; the theme names the box only, as before
    if kept and any(kept.values()):
        import target_box
        direction = f"{box}; {target_box.lacking_part(kept)}"
    log, stops = f"/tmp/{run}.log", f"{SC}/orchestration/loop/{run}/loop.jsonl"
    loop = f"python3 {SC}/orchestration/loop/helper/loop.py --run {run} --python {py} --budget {budget:g}"
    cond = f"{py} {FUNC_REL}/helper/conductor.py"
    push = f"git add -A strategy_designer_v2 && git commit -q -m \"{run}: records\" ; git push -q origin {run}"
    return "\n".join([
        f"You run loop run {run} of the research loop's campaign {cp}. Read CLAUDE.md first and obey it.",
        f"A task below is a TRACKED background task: the Bash tool with run_in_background and timeout 7200000 (2 hours). Never "
        f"detach (no nohup, setsid or &): this session must be told when a task ends, and stays awake while it runs.",
        f"1. If {py} does not exist: python3 -m venv {vd} && {vd}/bin/pip install -q -r trading-bot/requirements.txt",
        f"2. git fetch origin {wb} && (git checkout {run} 2>/dev/null || git checkout -b {run} origin/{wb}); git push -u origin {run} at once.",
        f"3. The records task (tracked): while true; do sleep 1200; {push}; done",
        f"4. The loop task (tracked), output to {log}: python3 {SC}/orchestration/run_brief/helper/run_brief.py "
        f"--run {run} --python {py} --data-use 2 --target-box \"{direction}\" --theme \"The run's target box: {box}.\" --budget {budget:g}",
        f"5. Wait for the tasks' notifications. When the loop task ends:",
        f"   - if {stops} has a line with \"stop\": go to 7;",
        f"   - else (its time limit, or it died): from strategy_designer_v2/steps_cards/: {cond} restart --campaign {cp} --run {run}",
        f"     If it prints \"stalled\": true, go to 6. Else start the loop task again (tracked), output to {log}: {loop}",
        f"   When the records task ends while the loop runs, start it again.",
        f"6. A stalled run (3 restarts in a row with no new finished idea): stop the loop task and the records task; {push};",
        f"   then {cond} done --campaign {cp} --run {run} --stalled ; go to 8.",
        f"7. When the loop has stopped: stop the records task; {cond} done --campaign {cp} --run {run}",
        f"8. Commit and push {run}. Never merge, never push another branch. Then stop."])


def merge_command(c, branch):
    return f"python3 {SC}/orchestration/night_merge/helper/night_merge.py {branch} --python {c['python']}"


def launch_action(c, r):
    return {"action": "launch", "run": r["run"], "branch": r["branch"], "target": r["target"], "budget": r["budget"],
            "session_prompt": session_prompt(c, r["run"], r["target"], r["budget"], r.get("kept"))}


def merge_action(c, r):
    if "run" not in r:                            # an approved branch
        return {"action": "merge", "branch": r["branch"], "approved": True, "command": merge_command(c, r["branch"])}
    return {"action": "merge", "run": r["run"], "branch": r["branch"], "command": merge_command(c, r["branch"])}


# --- the subcommands ---------------------------------------------------------------------------------------------------

def start(root, campaign, now, daily_budget, python, slots=4, run_budget=30.0, stop_count=None, branch=None,
          portfolio=None, variety="off"):
    if not campaign.endswith("_campaign") or not re.fullmatch(r"[a-z0-9_]+", campaign):
        sys.exit(f"{campaign}: a campaign's name is lower-case letters, digits and _, ending in _campaign")
    if daily_budget is None or daily_budget <= 0 or run_budget <= 0 or slots < 1:
        sys.exit("--daily-budget (required) and --run-budget are positive amounts; --slots at least 1")
    if variety not in VARIETY:
        sys.exit(f"--variety: one of {', '.join(VARIETY)}")
    d = campaign_dir(root, campaign)
    if (d / "campaign.json").exists():
        sys.exit(f"{campaign}: already started (its parameters are set once)")
    branch = branch or git(root, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    portfolio = portfolio or Portfolio(root)
    v = portfolio.last()
    c = {"campaign": campaign, "slots": slots, "run_budget": float(run_budget), "daily_budget": float(daily_budget),
         "stop_count": stop_count or slots, "python": python, "branch": branch, "at": stamp(now),
         **({"variety": variety} if variety != "off" else {})}         # off: the parameters as before
    d.mkdir(parents=True, exist_ok=True)
    write_atomic(d / "campaign.json", json.dumps(c, indent=1) + "\n")
    append(root, campaign, now, "start", version=v, strategies=len(portfolio.keys(v)))
    commit(root, campaign, "start")
    return c


def tick(root, campaign, now, ranking=None, portfolio=None, fetch=True, lacking=None):
    """One turn (card, "The rules"): records what is due now and returns {campaign, at, state, actions}."""
    c = params(root, campaign)
    if fetch and has_origin(root):
        git(root, "fetch", "-q", "--prune", "origin")
    lines = journal(root, campaign)
    runs = runs_of(lines)
    # rule 8: a launch decided and not recorded, whose branch exists, was done: recorded as found
    for r in runs.values():
        if not r["launched"] and branch_ref(root, r["branch"]):
            append(root, campaign, now, "launched", run=r["run"], found="its branch exists")
            r["launched"] = True
    held = [r for r in runs.values() if not r["merged"]]
    finished = []
    for r in held:
        if r["launched"]:
            m = done_mark(root, campaign, r["run"])
            if m:
                finished.append({**r, "done_at": m.get("at", ""), "stalled": bool(m.get("stalled"))})
    finished.sort(key=lambda r: (r["done_at"], r["run"]))
    lines = journal(root, campaign)
    st, why, reported = stopped(lines)
    actions, notes = [], []
    approved = [a for a in approved_of(lines).values() if not a["merged"]]
    # rule 3 and rule 6: a failed merge, or the stop count reached, stops the campaign
    failed = [r for r in held if r["merge_failed"]] + [a for a in approved if a["merge_failed"]]
    if not st and failed:
        why = f"the merge of {failed[0].get('run', failed[0]['branch'])} failed (the shared files may be half-changed: the operator looks)"
        append(root, campaign, now, "stop", why=why); st, reported = True, False
    if not st and streak(lines) >= c["stop_count"]:
        why = (f"{streak(lines)} merges in a row without the portfolio's strategies changing (stop count "
               f"{c['stop_count']}): a dead end means step back")
        append(root, campaign, now, "stop", why=why); st, reported = True, False
    if st and not reported:
        actions.append({"action": "report", "why": why})
    told = {l["run"] for l in lines if l["kind"] == "reported" and l.get("run")}
    stalled = [r["run"] for r in finished if r["stalled"]]
    for r in stalled:                             # a stalled run is merged like a finished one, and the operator told
        if r not in told:
            actions.append({"action": "report", "run": r,
                            "why": f"{r} stalled: {STALLS} restarts in a row with no new finished idea; its work is merged"})
    # rule 2: merges first, one at a time: the runs in the order they finished, then the approved branches in the order
    # of their approval (rule 11); no launch in the same tick
    due = [] if failed else finished + approved
    if due:
        r = due[0]
        if not r["merge"]:
            append(root, campaign, now, "merge", **({"run": r["run"], "branch": r["branch"]} if "run" in r else
                                                    {"branch": r["branch"], "approved": True}))
        actions.append(merge_action(c, r))
    elif not st:
        actions += launches(root, campaign, now, c, runs, held, ranking, notes, lacking)
    after = journal(root, campaign)
    held_after = [r["run"] for r in runs_of(after).values() if not r["merged"]]
    state = {"held": held_after, "finished": [r["run"] for r in finished], "free": c["slots"] - len(held_after),
             "spent_today": spent(runs_of(after), now), "stopped": st, "streak": streak(after)}
    pending = [a["branch"] for a in approved_of(after).values() if not a["merged"]]
    state.update({"approved": pending} if pending else {})
    state.update({"stalled": stalled} if stalled else {})
    append(root, campaign, now, "tick", **state, actions=[f"{a['action']} {a.get('run', a.get('branch', ''))}".strip() for a in actions],
           **({"notes": notes} if notes else {}))
    commit(root, campaign, "tick")
    return {"campaign": campaign, "at": stamp(now), "state": state, "actions": actions}


def spent(runs, now):
    """The day's spent budget (card, "The day's budget"): the budgets of the loop runs launched that UTC day."""
    return round(sum(r["budget"] for r in runs.values() if r["day"] == stamp(now)[:10]), 2)


def variant_of(c, n):
    """Rule 12: a campaign started with `--variety alternate` launches variety and normal runs in turn, by its launch
    count: the odd launches (1st, 3rd, ...) are variety runs. None for a campaign with variety off (no field)."""
    return None if c.get("variety", "off") == "off" else ("variety" if n % 2 else "normal")


def launches(root, campaign, now, c, runs, held, ranking, notes, lacking=None):
    """Rule 8, then rules 4 and 5: the launches decided and not done are printed again; each other free slot gets the
    ranking's next box above 0 no held slot searches, within the day's budget; rule 12: its variant."""
    out = [launch_action(c, r) for r in held if not r["launched"]]
    free = c["slots"] - len(held)
    if free <= 0:
        return out
    rows = (ranking or direction_ranking)()
    if rows is None:
        notes.append("the last version has no analysis: no direction, no launch")
        return out
    searched = {r["target"] for r in held}
    boxes = [f"{x['regime']}, {x['side']}" for x in rows if x["ranked"] > 0]
    boxes = [b for b in boxes if b not in searched]
    day = stamp(now)[:10]
    for _ in range(free):
        if not boxes:
            notes.append("no box left with money that no held slot searches: the slot stays free")
            break
        if spent(runs, now) + c["run_budget"] > c["daily_budget"] + 1e-9:
            if not any(l["kind"] == "pause" and l["day"] == day for l in journal(root, campaign)):
                append(root, campaign, now, "pause", day=day,
                       why=f"the day's budget: {spent(runs, now):g} of {c['daily_budget']:g} USD launched, a run is {c['run_budget']:g}")
            notes.append("the day's budget is spent: no launch until the next UTC day")
            break
        run = run_name(campaign, len(runs) + 1)
        box = boxes.pop(0)
        variant, extra = variant_of(c, len(runs) + 1), {}
        if variant:
            extra["variant"] = variant
        if variant == "variety":                  # the kinds the version in force lacks, read now (direction.md)
            v, lacked, kept = (lacking or portfolio_lacking)()
            extra.update(lacked=lacked, kept=kept, lacking_from=v)
        append(root, campaign, now, "launch", run=run, branch=run, target=box, budget=c["run_budget"],
               why=f"the direction's ranking's first box above 0 not searched by a held slot ({', '.join(sorted(searched)) or 'none held'})",
               **extra)
        runs[run] = runs_of([{"at": stamp(now), "kind": "launch", "run": run, "branch": run, "target": box,
                              "budget": c["run_budget"], **extra}])[run]
        searched.add(box)
        out.append(launch_action(c, runs[run]))
    return out


def record(root, campaign, now, what, run=None, session=None, why=None, portfolio=None, branch=None):
    """The result of an action, recorded by the conductor session (card, "The actions tick prints"), and committed."""
    line = record_line(root, campaign, now, what, run, session, why, portfolio, branch)
    who = run or (f"approved branch {branch}" if branch else None)
    commit(root, campaign, f"{who + ' ' if who else ''}{what}")
    return line


def approve(root, campaign, now, branch, why):
    """The operator's approval of a branch for the conductor to merge (card, rule 11), written by the designer on the
    operator's go: `approve <branch> by the operator <date> <why>`; committed."""
    params(root, campaign)
    if not branch or not why:
        sys.exit("approve: --branch and --why (the operator's go, in words)")
    line = append(root, campaign, now, "approve", branch=branch, by="the operator", why=why)
    commit(root, campaign, f"{branch} approved")
    return line


def record_line(root, campaign, now, what, run=None, session=None, why=None, portfolio=None, branch=None):
    lines = journal(root, campaign)
    runs = runs_of(lines)
    if what == "reported":
        return append(root, campaign, now, "reported", **({"run": run} if run else {}))
    if run is None and branch is not None:        # an approved branch's merge (rule 11)
        if branch not in approved_of(lines) or approved_of(lines)[branch]["merged"]:
            sys.exit(f"{branch}: not a branch approved for {campaign} and not yet merged")
        if what == "failed":
            return append(root, campaign, now, "failed", branch=branch, approved=True, of="merge", why=why or "")
        if what == "merged":
            portfolio = portfolio or Portfolio(root)
            before, v = last_strategies_version(lines), portfolio.last()
            a, b = portfolio.keys(before), portfolio.keys(v)
            return append(root, campaign, now, "merged", branch=branch, approved=True, version=v, strategies=len(b),
                          changed=a != b, added=sorted(set(b) - set(a)), removed=sorted(set(a) - set(b)))
        sys.exit(f"record: an approved branch's result is merged or failed, not {what}")
    if run not in runs:
        sys.exit(f"{run}: not a loop run of {campaign} (a run started by hand is not the conductor's)")
    if what == "launched":
        return append(root, campaign, now, "launched", run=run, **({"session": session} if session else {}))
    if what == "failed":
        return append(root, campaign, now, "failed", run=run, of="merge" if runs[run]["merge"] else "launch", why=why or "")
    if what == "merged":
        portfolio = portfolio or Portfolio(root)
        before, v = last_strategies_version(lines), portfolio.last()
        a, b = portfolio.keys(before), portfolio.keys(v)
        return append(root, campaign, now, "merged", run=run, version=v, strategies=len(b),
                      changed=a != b, added=sorted(set(b) - set(a)), removed=sorted(set(a) - set(b)))
    sys.exit(f"record: unknown result {what}")


STALLS = 3     # restarts in a row with no new finished idea that stop a run (the operator, 2026-12-04)


def loop_journal(root, run):
    f = Path(root) / SC / "orchestration" / "loop" / run / "loop.jsonl"
    return [json.loads(l) for l in f.read_text().splitlines() if l.strip()] if f.exists() else []


def finished_ideas(root, run):
    """The run's finished ideas, as the loop counts them (loop.py, `unfinished`): the rows of run_idea's table, a row
    being a turn's result. Returned as (rows, latest end time), so a re-run idea whose row is rewritten counts."""
    f = Path(root) / SC / "orchestration" / "run_idea" / run / "table.json"
    rows = json.loads(f.read_text()) if f.exists() else []
    return [len(rows), max((r.get("finished_at", "") for r in rows), default="")]


def restarts_file(root, campaign, run):
    return campaign_dir(root, campaign) / "restarts" / f"{run}.jsonl"


def restart(root, campaign, run, now):
    """A loop run's session restarts its loop (the loop task ended with no stop line): recorded on the run's branch, with
    the run's finished ideas. **A stall**: a restart with no new finished idea since the previous restart (since the
    launch, for the first). `stalled` when the last STALLS restarts are all stalls: the session then stops the run."""
    f = restarts_file(root, campaign, run)
    lines = [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []
    fin = finished_ideas(root, run)
    stall = fin == (lines[-1]["finished"] if lines else [0, ""])
    lines.append({"run": run, "at": stamp(now), "finished": fin, "stall": stall})
    f.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(f, "".join(json.dumps(l) + "\n" for l in lines))
    n = 0
    for l in reversed(lines):
        if not l["stall"]:
            break
        n += 1
    commit(root, campaign, f"{run} restart")
    return {"run": run, "restarts": len(lines), "stall": stall, "stalls_in_a_row": n, "stalled": n >= STALLS}


def done(root, campaign, run, now, stalled=False):
    """A loop run's done mark, written in its session on its branch: the loop's stop line (orchestration/loop/<run>/
    loop.jsonl), or none when the loop wrote none (a stalled run, a run marked done by hand). The spend is the stop
    line's, else the journal's last one (the last turn's `spent_before`: a turn in progress is not counted)."""
    lj = loop_journal(root, run)
    stops = [l for l in lj if "stop" in l]
    spends = [l.get("spent", l.get("spent_before")) for l in lj if "spent" in l or "spent_before" in l]
    mark = {"run": run, "at": stamp(now), "stop": stops[-1].get("stop") if stops else None,
            "spent": stops[-1].get("spent") if stops else (spends[-1] if spends else None)}
    if stalled:
        mark["stalled"] = True
    d = campaign_dir(root, campaign) / "done"
    d.mkdir(parents=True, exist_ok=True)
    write_atomic(d / f"{run}.json", json.dumps(mark, indent=1) + "\n")
    commit(root, campaign, f"{run} done")
    return mark


def observe(lines, portfolio):
    """The observation of a campaign with variety (card, "Reading a variety campaign"): per variant, its runs launched
    and merged, their candidates and the candidates admitted to the portfolio (both in the version in force: a key
    `<run>__<idea>` of one of its runs), its merges that changed the portfolio's strategies, the strategies those
    merges added, and the days its runs were launched (runs of one variant are compared only with runs of the other
    launched in the same period)."""
    runs = runs_of(lines)
    v = portfolio.last()
    cands, books = portfolio.candidates(v), portfolio.keys(v)
    merged = {l["run"]: l for l in lines if l["kind"] == "merged" and l.get("run") and not l.get("approved")}
    out = {}
    for name in ("variety", "normal"):
        rs = [r for r in runs.values() if r.get("variant") == name]
        names = {r["run"] for r in rs}
        of = lambda keys: sorted(k for k in keys if k.split("__", 1)[0] in names)
        ms = [merged[r] for r in sorted(names) if r in merged]
        out[name] = {"runs": len(rs), "merged": len(ms), "candidates": len(of(cands)), "admitted": len(of(books)),
                     "merges_that_changed": sum(bool(m["changed"]) for m in ms),
                     "strategies_added": sum(len(m.get("added", [])) for m in ms),
                     "launched_from": min((r["day"] for r in rs), default=None),
                     "launched_to": max((r["day"] for r in rs), default=None),
                     "admitted_keys": of(books)}
    return {"version": v, **out}


def status(root, campaign, now, portfolio=None):
    c, lines = params(root, campaign), journal(root, campaign)
    runs = runs_of(lines)
    st, why, _ = stopped(lines)
    rows = []
    for r in runs.values():
        ref = branch_ref(root, r["branch"])
        life = ("merged" if r["merged"] else "merge failed" if r["merge_failed"] else
                "finished" if r["launched"] and done_mark(root, campaign, r["run"]) else
                "running" if r["launched"] else "decided, not started")
        mark = done_mark(root, campaign, r["run"]) if r["launched"] else None
        rows.append({"run": r["run"], "target": r["target"], "life": life,
                     "last_commit": last_commit(root, ref) if ref else None,
                     **({"stalled": True} if mark and mark.get("stalled") else {})})
    if c.get("variety", "off") != "off":
        for row, r in zip(rows, runs.values()):
            row["variant"] = r.get("variant")
    return {"campaign": campaign, "parameters": c, "stopped": st, "why": why, "streak": streak(lines),
            "spent_today": spent(runs, now), "runs": rows,
            **({"variants": observe(lines, portfolio or Portfolio(root))} if c.get("variety", "off") != "off" else {}),
            "approved": [{"branch": b, "life": "merged" if x["merged"] else "merge failed" if x["merge_failed"] else
                          "to merge"} for b, x in approved_of(lines).items()]}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("command", choices=["start", "tick", "record", "done", "restart", "status", "stop", "resume", "approve"])
    a.add_argument("result", nargs="?", choices=["launched", "merged", "failed", "reported"])
    a.add_argument("--campaign", required=True)
    a.add_argument("--run")
    a.add_argument("--daily-budget", type=float)
    a.add_argument("--run-budget", type=float, default=DEFAULTS["run_budget"])
    a.add_argument("--slots", type=int, default=DEFAULTS["slots"])
    a.add_argument("--stop-count", type=int)
    a.add_argument("--python")
    a.add_argument("--branch")
    a.add_argument("--session")
    a.add_argument("--why")
    a.add_argument("--variety", choices=VARIETY, default=DEFAULTS["variety"])
    a.add_argument("--stalled", action="store_true")
    args = a.parse_args()
    now = datetime.now(timezone.utc)
    if args.command == "start":
        if not args.python:
            sys.exit("--python: the pinned venv's interpreter in the sessions (common/pinned_environment.md)")
        out = start(ROOT, args.campaign, now, args.daily_budget, args.python, args.slots, args.run_budget,
                    args.stop_count, args.branch, variety=args.variety)
    elif args.command == "tick":
        out = tick(ROOT, args.campaign, now)
    elif args.command == "record":
        if not args.result:
            sys.exit("record: launched, merged, failed or reported")
        out = record(ROOT, args.campaign, now, args.result, args.run, args.session, args.why, branch=args.branch)
    elif args.command == "approve":
        out = approve(ROOT, args.campaign, now, args.branch, args.why)
    elif args.command == "done":
        if not args.run:
            sys.exit("done: --run")
        out = done(ROOT, args.campaign, args.run, now, stalled=args.stalled)
    elif args.command == "restart":
        if not args.run:
            sys.exit("restart: --run")
        out = restart(ROOT, args.campaign, args.run, now)
    elif args.command == "status":
        out = status(ROOT, args.campaign, now)
    elif args.command == "stop":
        params(ROOT, args.campaign)
        out = append(ROOT, args.campaign, now, "stop", why=args.why or "the operator")
        commit(ROOT, args.campaign, "stop")
    else:
        params(ROOT, args.campaign)
        out = append(ROOT, args.campaign, now, "resume")
        commit(ROOT, args.campaign, "resume")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    import pinned  # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()

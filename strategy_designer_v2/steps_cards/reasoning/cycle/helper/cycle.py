"""cycle: a reasoning campaign (topic 72; common/reasoning_cycle.md; reasoning/cycle/card.md).

  python3 reasoning/cycle/helper/cycle.py --campaign C --python VENV [--portfolio P] [--budget USD] [--turns N]
      [--steps STEPS.json] [--root DIR]          (the last two for the proof's stubs only)

The diagnosis once, then turns: rebuild the register from the steps' files, choose one open hypothesis by the rule
(the aspect with the fewest verdicts, a hypothesis never tested before a retest, the cheapest test kind, the oldest id),
plan its test, run it (a comparison), read it, challenge it. A pipeline plan is a research direction
(common/direction.md): the cycle writes it in directions/ for run_brief, ranked by its gap in the report
(common/reasoning_cycle.md); an untestable plan is reported. A hypothesis out of the layer's frame is never chosen; a
pipeline child waits for its parent's verdict to be supported. Every step call is one journal line; a step whose output
exists is not called again; it stops on the budget, the turns, or no open hypothesis left, and writes the report. It
decides nothing but which hypothesis comes next; it changes nothing that trades.
"""
import argparse, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REASONING = HERE.parents[1]                      # strategy_designer_v2/steps_cards/reasoning
STEPS_CARDS = REASONING.parent
REPO = STEPS_CARDS.parents[1]
sys.path.insert(0, str(STEPS_CARDS / "common"))
from lib import utc_now, write_atomic, SERVICE_REFUSED, frame_aspects  # noqa: E402  (common/lib.py)
import portfolio_gap  # noqa: E402  (the portfolio's gap, common/portfolio_gap.md: a direction's gap size)

DEFAULT_PORTFOLIO = REPO / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json"
# The steps' scripts (reasoning/README.md, the contracts); --steps replaces them (the proof's stubs).
SCRIPTS = {"diagnosis": REASONING / "diagnosis" / "helper" / "diagnose.py",
           "plan_test": REASONING / "plan_test" / "helper" / "plan_test.py",
           "comparison": REASONING / "comparison" / "helper" / "compare.py",
           "read_test": REASONING / "read_test" / "helper" / "read_test.py",
           "challenge": REASONING / "challenge" / "helper" / "challenge.py"}
# The fixed list of aspects (common/hypothesis.md), in its order.
ASPECTS = ["market", "data drawn", "information", "regime", "ideas", "test", "judge", "portfolio", "sizing",
           "execution"]
# The cheapest test first (reasoning_cycle.md): the layer's test kinds (common/hypothesis.md, the frame; R4).
KIND_RANK = {"comparison": 0, "pipeline": 1}
RUN_STEP = {"comparison": "comparison"}          # a plan's kind -> the code step that runs it
BODY = {"comparison": "spec"}                    # a plan's kind -> the key of what is run
OUT_OF_FRAME = "out of frame"                    # common/hypothesis.md, `status`
DIRECTION = "research direction"                 # the status of a hypothesis whose direction is written
WAITING = "waiting for its parent"               # a pipeline child before its parent is supported
RUN_BRIEF = "strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py"


class Stop(Exception):
    """The campaign stops: its reason, and the exit code (0 for a stop rule, else the failure's)."""

    def __init__(self, reason, code=0):
        super().__init__(reason)
        self.reason, self.code = reason, code


def read(path):
    """A JSON file, or None when it is absent or unreadable."""
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return None


def test_id(h, k):
    """Test k of hypothesis h: H001 for the first, H001.k after (card: "A test of a hypothesis")."""
    return h if k == 1 else f"{h}.{k}"


def id_number(h):
    m = re.search(r"(\d+)", h)
    return int(m.group(1)) if m else 10 ** 9


class Campaign:
    """A campaign's files: the steps' folders under `root`, the cycle's own under root/cycle/C_run."""

    def __init__(self, name, root=REASONING, scripts=None, python=None, portfolio=None):
        self.name, self.root = name, Path(root)
        self.scripts = dict(SCRIPTS, **(scripts or {}))
        self.python = python or sys.executable
        self.portfolio = portfolio
        self.dir = self.root / "cycle" / f"{name}_run"

    # -- where each step's file of a test is
    def step_dir(self, step):
        return self.root / step / f"{self.name}_run"

    def plan_file(self, t):
        """The plan of test t: a copied redo in the cycle's plans/, else plan_test's file."""
        copied = self.dir / "plans" / f"{t}.json"
        return copied if copied.exists() else self.step_dir("plan_test") / f"{t}.json"

    def result_file(self, t, kind):
        return self.step_dir(RUN_STEP[kind]) / f"{t}.json" if kind in RUN_STEP else None

    # -- the hypotheses and their tests, from the steps' files
    def hypotheses(self):
        out = {}
        for folder in (self.step_dir("diagnosis") / "hypotheses", self.step_dir("read_test") / "hypotheses"):
            for f in sorted(folder.glob("*.json")) if folder.is_dir() else []:
                h = read(f)
                if isinstance(h, dict) and h.get("id"):
                    out.setdefault(h["id"], dict(h, file=str(f.relative_to(self.root))))
        return out

    def tests(self, h):
        """Every test of h that has a plan, in order: {test, plan, result, reading, challenge}."""
        out, k = [], 1
        while True:
            t = test_id(h, k)
            plan = read(self.plan_file(t))
            if not isinstance(plan, dict):
                return out
            kind = plan.get("kind")
            rf = self.result_file(t, kind)
            out.append({"test": t, "plan": plan, "result": read(rf) if rf else None,
                        "reading": read(self.step_dir("read_test") / f"{t}.json"),
                        "challenge": read(self.step_dir("challenge") / f"{t}.json")})
            k += 1

    def register(self):
        """The register (card: "The status of a hypothesis"), rebuilt from the files, keyed by id."""
        reg = {}
        for hid, h in self.hypotheses().items():
            tests = self.tests(hid)
            status, redo, request, direction = h.get("status") or "open", None, h.get("request"), None
            if status not in ("open", "untestable", OUT_OF_FRAME):
                status = "open"           # a file's status other than these is the writer's, not a verdict
            if status == OUT_OF_FRAME:
                tests = []                # never tested by the layer (R4)
            if tests:
                last = tests[-1]
                kind = last["plan"].get("kind")
                if kind == "untestable":
                    status, request = "untestable", last["plan"].get("request") or request
                elif kind == "pipeline":
                    status, direction = DIRECTION, last["plan"].get("direction") or last["plan"].get("brief")
                elif last["challenge"]:
                    if last["challenge"].get("decision") == "reopen":
                        status, redo = "open", last["challenge"].get("redo")
                    else:
                        status = (last["reading"] or {}).get("verdict") or "open"
                else:
                    status = "open"
            entry = {k: h.get(k) for k in ("id", "parent", "aspect", "statement", "if_true", "if_false", "test_kind",
                                           "source", "gap_points", "gap_evidence", "rests_on")}
            entry.update({"status": status, "file": h["file"], "redo": redo, "request": request,
                          "direction": direction,
                          "tests": [{"test": t["test"], "kind": t["plan"].get("kind"),
                                     "verdict": (t["reading"] or {}).get("verdict"),
                                     "outcome_met": (t["reading"] or {}).get("outcome_met"),
                                     "reading": (t["reading"] or {}).get("reading"),
                                     "decision": (t["challenge"] or {}).get("decision"),
                                     } for t in tests]})
            reg[hid] = entry
        # A research direction rests on a supported hypothesis (common/direction.md): a pipeline child not yet planned
        # waits until its parent is supported.
        for e in reg.values():
            parent = reg.get(e.get("parent") or "")
            if e["status"] == "open" and not e["tests"] and e.get("test_kind") == "pipeline" and parent \
                    and parent["status"] != "supported":
                e["status"] = WAITING
            e["next_test"], e["next_kind"] = self.next_test(e)
        return reg

    @staticmethod
    def next_test(entry):
        """For an open hypothesis: the id of the test its turn works on and that test's kind. The latest test if it is
        not finished (no challenge yet), else a new one: its kind is the redo's, else the hypothesis's test_kind."""
        if entry["status"] != "open":
            return None, None
        tests = entry["tests"]
        if tests and not tests[-1]["decision"]:
            return tests[-1]["test"], tests[-1]["kind"]
        kind = (entry["redo"] or {}).get("kind") if entry["redo"] else entry.get("test_kind")
        return test_id(entry["id"], len(tests) + 1), kind


def verdicts_by_aspect(reg):
    """The verdicts given in the campaign, counted by aspect (every read_test file of every test)."""
    n = {a: 0 for a in ASPECTS}
    for e in reg.values():
        n[e.get("aspect")] = n.get(e.get("aspect"), 0) + sum(1 for t in e["tests"] if t["verdict"])
    return n


def choose(reg):
    """The rule of reasoning_cycle.md: among the open hypotheses, the aspect tested least, then a hypothesis never tested
    before a retest, then the cheapest test kind, then the oldest id. Returns the entry, or None when none is open."""
    n = verdicts_by_aspect(reg)
    open_ = [e for e in reg.values() if e["status"] == "open"]
    if not open_:
        return None
    return min(open_, key=lambda e: (n.get(e.get("aspect"), 0), 1 if e["tests"] else 0,
                                     KIND_RANK.get(e["next_kind"], len(KIND_RANK)), id_number(e["id"]), e["id"]))


class Cycle:
    """Runs a campaign: the journal, the stops, the turns, the report."""

    def __init__(self, camp, budget=None, turns=None):
        self.c, self.budget, self.turns = camp, budget, turns
        self.c.dir.mkdir(parents=True, exist_ok=True)
        self.journal = self.c.dir / "journal.jsonl"
        self.index = self.c.dir / "INDEX.md"
        self.turn = self.finished_turns() + 1

    # -- the record
    def lines(self):
        if not self.journal.exists():
            return []
        return [json.loads(l) for l in self.journal.read_text().splitlines() if l.strip()]

    def spent(self):
        return round(sum(l.get("usd") or 0.0 for l in self.lines()), 6)

    def finished_turns(self):
        if not self.index.exists():
            return 0
        return sum(1 for l in self.index.read_text().splitlines() if re.match(r"^\| \d+ \|", l))

    def write(self, entry):
        entry = dict({"at": utc_now(), "campaign": self.c.name, "turn": self.turn}, **entry)
        with open(self.journal, "a") as fh:
            fh.write(json.dumps(entry) + "\n")

    def rel(self, p):
        p = Path(p)
        try:
            return str(p.resolve().relative_to(self.c.root.resolve())) if p.exists() else f"{p.name} (not written)"
        except ValueError:
            return str(p)

    # -- one step call
    def step(self, name, test, args, output, cost_file=None, not_run=None):
        """Call a step unless its output exists. The budget is checked before a call; the call that crosses it
        finishes. Its USD is the `cost` of its file (cost_file, else output). A failure stops the campaign, except a
        failure whose output holds `not_run` (a step's words for "cannot run yet"): journalled "not run", and False
        returned."""
        if Path(output).exists():
            self.write({"step": name, "hypothesis": test, "action": "skipped: its output exists", "usd": 0.0,
                        "seconds": 0.0, "outputs": [self.rel(output)], "log": None})
            return
        if self.budget is not None and self.spent() >= self.budget:
            raise Stop(f"the budget: {self.spent():.2f} USD spent, budget {self.budget:.2f} USD (before {name} on {test})")
        logs = self.c.dir / "logs" / test
        logs.mkdir(parents=True, exist_ok=True)
        env = dict(os.environ, REASONING_ROOT=str(self.c.root))
        t0 = time.time()
        p = subprocess.run([self.c.python, str(self.c.scripts[name])] + [str(a) for a in args],
                           capture_output=True, text=True, env=env)
        secs = round(time.time() - t0, 2)
        (logs / f"{name}.txt").write_text(p.stdout + p.stderr)
        cost = (read(cost_file or output) or {}).get("cost") if Path(cost_file or output).exists() else None
        action = "called" if not p.returncode else f"called: its helper failed (exit {p.returncode})"
        if not p.returncode and not Path(output).exists():
            action = "called: it wrote nothing"
        last = ((p.stdout + p.stderr).strip().splitlines() or [""])[-1][:300]
        if p.returncode and not_run and not_run in p.stdout + p.stderr:
            action = f"not run: {last}"
        self.write({"step": name, "hypothesis": test, "action": action, "usd": round(float(cost or 0.0), 6),
                    "seconds": secs, "outputs": [self.rel(output)], "log": self.rel(logs / f"{name}.txt")})
        if action.startswith("not run"):
            return False
        if action != "called":
            raise Stop(f"{name} on {test}: {action[len('called: '):]}" + (f": {last}" if last else ""),
                       SERVICE_REFUSED if p.returncode == SERVICE_REFUSED else 1)

    # -- the campaign
    def diagnosis(self):
        hyp = self.c.step_dir("diagnosis") / "hypotheses"
        if hyp.exists():
            return
        args = ["--campaign", self.c.name] + (["--portfolio", self.c.portfolio] if self.c.portfolio else [])
        turn, self.turn = self.turn, 0                     # the diagnosis is the campaign's start: turn 0
        try:
            self.step("diagnosis", "diagnosis", args, hyp, cost_file=self.c.step_dir("diagnosis") / "call.json")
        finally:
            self.turn = turn

    def run_turn(self, e):
        """One turn on the chosen hypothesis's current test. Returns what happened, for the index."""
        c, t = self.c, e["next_test"]
        plan_path = c.plan_file(t)
        if not plan_path.exists():
            if e["redo"] and e["tests"]:
                plan_path = c.dir / "plans" / f"{t}.json"
                plan_path.parent.mkdir(parents=True, exist_ok=True)
                write_atomic(plan_path, json.dumps(dict(e["redo"], hypothesis=t,
                                                        redo_of=e["tests"][-1]["test"], cost=0.0), indent=2) + "\n")
                self.write({"step": "plan_test", "hypothesis": t, "action": "copied: the challenge's redo",
                            "usd": 0.0, "seconds": 0.0, "outputs": [self.rel(plan_path)], "log": None})
            else:
                self.step("plan_test", t, ["--campaign", c.name, "--hypothesis", t],
                          c.step_dir("plan_test") / f"{t}.json")
                plan_path = c.plan_file(t)
        plan = read(plan_path) or {}
        kind = plan.get("kind")
        if kind == "pipeline":
            out = write_direction(c, e, plan)
            self.write({"step": "run", "hypothesis": t, "action": "written: the research direction, for run_brief "
                        "(not run by the cycle)", "usd": 0.0, "seconds": 0.0, "outputs": [self.rel(out)], "log": None})
            return kind, DIRECTION
        if kind == "untestable":
            self.write({"step": "run", "hypothesis": t, "action": "not run: untestable (an information request)",
                        "usd": 0.0, "seconds": 0.0, "outputs": [], "log": None})
            return kind, "untestable"
        if kind not in RUN_STEP:
            raise Stop(f"plan_test on {t}: a plan of unknown kind {kind!r} ({self.rel(plan_path)})", 1)
        given = c.dir / "inputs" / f"{t}.json"
        given.parent.mkdir(parents=True, exist_ok=True)
        body = plan.get(BODY[kind])
        # Derived from the plan, written every time: a stale input (from a plan since replaced) is never run.
        write_atomic(given, json.dumps(body, indent=2) + "\n")
        self.step(RUN_STEP[kind], t, [given, "--out", c.result_file(t, kind)], c.result_file(t, kind))
        self.step("read_test", t, ["--campaign", c.name, "--hypothesis", t], c.step_dir("read_test") / f"{t}.json")
        self.step("challenge", t, ["--campaign", c.name, "--hypothesis", t], c.step_dir("challenge") / f"{t}.json")
        verdict = (read(c.step_dir("read_test") / f"{t}.json") or {}).get("verdict")
        decision = (read(c.step_dir("challenge") / f"{t}.json") or {}).get("decision")
        return kind, f"{verdict}, {decision}"

    def end_turn(self, e, kind, what):
        usd = sum(l.get("usd") or 0.0 for l in self.lines() if l.get("turn") == self.turn)
        if not self.index.exists():
            write_atomic(self.index, f"# Campaign {self.c.name}: one line per turn\n\n"
                                     "| Turn | Test | Aspect | Kind | What happened | USD |\n|---|---|---|---|---|---|\n")
        with open(self.index, "a") as fh:
            fh.write(f"| {self.turn} | {e['next_test']} | {e.get('aspect')} | {kind} | {what} | {usd:.2f} |\n")
        self.turn += 1

    def unfinished(self, reg):
        """A turn stopped midway (journal lines of the current turn, no index line) is finished first on resume: its
        hypothesis, if still open on that test. Else None (the rule chooses)."""
        tests = [l["hypothesis"] for l in self.lines() if l.get("turn") == self.turn and l.get("step") != "stop"
                 and l.get("hypothesis") not in (None, "diagnosis")]
        if tests:
            e = reg.get(tests[-1].split(".")[0])
            if e and e["status"] == "open" and e["next_test"] == tests[-1]:
                return e
        return None

    def save_register(self):
        reg = self.c.register()
        write_atomic(self.c.dir / "hypotheses.json", json.dumps(list(reg.values()), indent=2) + "\n")
        return reg

    def run(self):
        """The campaign until a stop; returns (reason, exit code). The report is written at every stop."""
        try:
            self.diagnosis()
            while True:
                reg = self.save_register()
                if self.turns is not None and self.finished_turns() >= self.turns:
                    raise Stop(f"the turns: {self.finished_turns()} turns done, --turns {self.turns}")
                e = self.unfinished(reg) or choose(reg)
                if e is None:
                    raise Stop("no open hypothesis remains")
                kind, what = self.run_turn(e)
                self.end_turn(e, kind, what)
        except Stop as s:
            self.save_register()
            self.write({"step": "stop", "hypothesis": None, "action": s.reason, "usd": 0.0, "seconds": 0.0,
                        "outputs": [], "log": None})
            write_atomic(self.c.dir / "report.md", report(self.c, self.lines(), s.reason))
            return s.reason, s.code


def theme_text(direction, gap=None):
    """The theme given to run_brief (common/direction.md): the direction's theme, the information it reads, and the
    gap it targets as measured (common/portfolio_gap.md), so that steps 1 and 2 aim where the portfolio loses."""
    theme = " ".join(str((direction or {}).get("theme") or (direction or {}).get("theory") or "").split())
    info = (direction or {}).get("information")
    theme += f" The information it reads: {info}." if info and info.lower() not in theme.lower() else ""
    if gap:
        theme += (f" Why it would strengthen the portfolio: {gap} A strategy found here helps only if it earns when "
                  "the portfolio loses, or moves apart from the strategies it holds; one that falls with them does not.")
    return theme


def diagnosis_facts(camp):
    """The campaign's diagnosis facts (diagnosis/C_run/facts.json), {} when absent."""
    f = camp.step_dir("diagnosis") / "facts.json"
    return read(f) or {} if f.exists() else {}


def write_direction(camp, e, plan):
    """The research direction of hypothesis e, from its pipeline plan (common/direction.md): directions/<H>.json and
    <H>.theme.txt in the cycle's folder. Its rank is set by the report (`ranked_directions`)."""
    d = camp.dir / "directions"
    d.mkdir(parents=True, exist_ok=True)
    direction = plan.get("direction") or plan.get("brief") or {}
    hid = e["id"]
    facts = diagnosis_facts(camp)
    box = direction.get("target_box")
    gap_line = portfolio_gap.gap_line(facts, box)       # the gap, written by code from the diagnosis (common/portfolio_gap.md)
    theme = theme_text(direction, gap_line)
    write_atomic(d / f"{hid}.theme.txt", theme + "\n")
    rec = {"hypothesis": hid, "parent": e.get("parent"), "aspect": e.get("aspect"), "statement": e.get("statement"),
           "theme": theme, "target_box": direction.get("target_box"), "information": direction.get("information"),
           "gap": gap_line or e.get("gap_evidence") or one_line(e.get("rests_on")),
           "gap_points": portfolio_gap.gap_points(facts, box), "gap_reading": e.get("gap_evidence"),
           "evidence": {"hypothesis": e.get("file"), "parent": e.get("parent"), "plan": str(camp.plan_file(e["next_test"]).relative_to(camp.root))
                        if camp.plan_file(e["next_test"]).is_relative_to(camp.root) else str(camp.plan_file(e["next_test"]))},
           "expected": plan.get("expected"), "why": plan.get("why"), "rank": None,
           "command": run_brief_command(camp, hid, direction.get("target_box"))}
    write_atomic(d / f"{hid}.json", json.dumps(rec, indent=2, ensure_ascii=False) + "\n")
    return d / f"{hid}.json"


def run_brief_command(camp, hid, box):
    """The run_brief call that researches the direction (orchestration/run_brief/card.md; the night's data use 2)."""
    rel = (camp.dir / "directions" / f"{hid}.theme.txt")
    try:
        rel = rel.relative_to(REPO)
    except ValueError:
        pass
    return (f'python3 {RUN_BRIEF} --run {camp.name}_{hid.lower()}_run --python VENV_PYTHON --theme "$(cat {rel})" '
            f'--data-use 2' + (f' --target-box "{box}"' if box else ""))


def ranked_directions(camp):
    """The campaign's research directions, ranked by one rule (common/reasoning_cycle.md): the gap size in points of
    return, largest first, ties to the oldest id; a direction with no measured size after them, oldest first. Each
    file's `rank` is written."""
    d = camp.dir / "directions"
    recs = [r for r in (read(f) for f in sorted(d.glob("H*.json"))) if isinstance(r, dict)] if d.is_dir() else []
    measured = sorted([r for r in recs if isinstance(r.get("gap_points"), (int, float))],
                      key=lambda r: (-r["gap_points"], id_number(r["hypothesis"])))
    unmeasured = sorted([r for r in recs if not isinstance(r.get("gap_points"), (int, float))],
                        key=lambda r: id_number(r["hypothesis"]))
    out = measured + unmeasured
    for k, r in enumerate(out, 1):
        if r.get("rank") != k:
            r["rank"] = k
            write_atomic(d / f"{r['hypothesis']}.json", json.dumps(r, indent=2, ensure_ascii=False) + "\n")
    return out


def report(camp, lines, reason):
    """The campaign's report (card: Visibility), from the register and the journal."""
    reg = camp.register()
    n = verdicts_by_aspect(reg)
    calls = [l for l in lines if l.get("action", "").startswith("called")]
    usd = sum(l.get("usd") or 0.0 for l in lines)
    out = [f"# Reasoning campaign {camp.name}: report", "",
           f"- Stopped: {reason}.",
           f"- Turns: {sum(1 for l in (camp.dir / 'INDEX.md').read_text().splitlines() if re.match(r'^[|] [0-9]+ [|]', l)) if (camp.dir / 'INDEX.md').exists() else 0}"
           f"; step calls: {len(calls)}; cost: {usd:.2f} USD.",
           f"- Portfolio: {camp.portfolio or 'the live portfolio (default)'}.",
           "- It changes nothing that trades: the changes below go to the operator.", "",
           "## The hypotheses", "",
           "| Id | Parent | Aspect | Status | Tests (verdict, challenge) | Statement | Latest reading |",
           "|---|---|---|---|---|---|---|"]
    for e in sorted(reg.values(), key=lambda e: (id_number(e["id"]), e["id"])):
        tests = "; ".join(f"{t['test']}: {t['kind']}" + (f", {t['verdict']}, {t['decision'] or 'not challenged'}"
                                                         if t["verdict"] else "") for t in e["tests"]) or "none yet"
        latest = next((t["reading"] for t in reversed(e["tests"]) if t["reading"]), "")
        out.append(f"| {e['id']} | {e.get('parent') or '-'} | {e.get('aspect')} | {e['status']} | {tests} | "
                   f"{one_line(e.get('statement'))} | {one_line(latest) or '-'} |")
    frame = frame_aspects()
    out += ["", "## The aspects of the layer's frame (`common/hypothesis.md`, \"What the reasoning layer writes\")", "",
            "An aspect with no verdict is **not tested**: it is a next thing to test, never a conclusion.", "",
            "| Aspect | Verdicts | State |", "|---|---|---|"]
    tested, untested = [], []
    for a in frame:
        hs = [e for e in reg.values() if e.get("aspect") == a]
        if n.get(a):
            counts = {}
            for e in hs:
                for t in e["tests"]:
                    if t["verdict"]:
                        counts[t["verdict"]] = counts.get(t["verdict"], 0) + 1
            tested.append(a)
            out.append(f"| {a} | {n[a]} | tested ({', '.join(f'{v} {k}' for k, v in sorted(counts.items()))}) |")
        else:
            untested.append(a)
            why = ", ".join(f"{e['id']} {e['status']}" for e in hs) if hs else "no hypothesis yet"
            nxt = ("a hypothesis to write (diagnosis or reading)" if not hs else
                   "its turn" if any(e["status"] == "open" for e in hs) else
                   "the operator's decision (information request or research direction)")
            out.append(f"| {a} | 0 | not tested: {why}; next: {nxt} |")
    out += ["", f"Tested: {len(tested)} of {len(frame)} ({', '.join(tested) or 'none'}). "
                f"Not tested: {len(untested)} ({', '.join(untested) or 'none'}).", ""]
    out += ["## The hypotheses out of the frame (R4: a rule of the workflow or a change of the portfolio; never tested by the layer)", ""]
    oof = [e for e in reg.values() if e["status"] == OUT_OF_FRAME]
    out += [f"- {e['id']} ({e.get('aspect')}, {e.get('test_kind')}): {one_line(e.get('statement'))}" for e in oof] or ["None."]
    out += ["", "## The information requests (`common/information.md`)", ""]
    reqs = [e for e in reg.values() if e["status"] == "untestable"]
    out += [f"- {e['id']} ({e.get('aspect')}): {one_line(json.dumps(e['request']) if isinstance(e['request'], (dict, list)) else e['request']) or 'no request written'}" for e in reqs] or ["None."]
    out += ["", "## The cost", "", "| Step | Calls | USD | Seconds |", "|---|---|---|---|"]
    for s in list(SCRIPTS):
        ls = [l for l in calls if l["step"] == s]
        if ls:
            out.append(f"| {s} | {len(ls)} | {sum(l['usd'] for l in ls):.2f} | {sum(l['seconds'] for l in ls):.1f} |")
    out.append(f"| all | {len(calls)} | {usd:.2f} | {sum(l.get('seconds') or 0 for l in calls):.1f} |")
    out += ["", "## The research directions, ranked (`common/direction.md`; the rule: `common/reasoning_cycle.md`)", "",
            "Ranked by the gap size (`common/portfolio_gap.md`): the portfolio's loss in points over its deepest falls "
            "in the direction's market state, carried by the sides other than the direction's own, written by code from "
            "the diagnosis; largest first; a direction with no box after them, \"size not measured\". Each is one `run_brief` call (its file in `directions/`).", ""]
    ranked = ranked_directions(camp)
    waiting = [e for e in reg.values() if e["status"] == WAITING]
    if ranked:
        out += ["| Rank | Hypothesis | Gap (points) | Box | Information | Theme | Evidence |", "|---|---|---|---|---|---|---|"]
        out += [f"| {r['rank']} | {r['hypothesis']} (from {r.get('parent') or 'the diagnosis'}) | "
                f"{r['gap_points'] if isinstance(r.get('gap_points'), (int, float)) else 'size not measured'} | "
                f"{r.get('target_box') or '-'} | {r.get('information') or '-'} | {one_line(r.get('theme'))} | {one_line(r.get('gap'))} |"
                for r in ranked]
        out += ["", "The commands (`VENV_PYTHON`: the pinned venv):", ""]
        out += [f"{r['rank']}. `{r['command']}`" for r in ranked]
    else:
        supported = [e["id"] for e in reg.values() if e["status"] == "supported"]
        out.append("None yet: " + (f"supported {', '.join(supported)}; their directions are planned on their turn."
                                   if supported else "no hypothesis supported in this campaign."))
    if waiting:
        out += ["", "Directions waiting for their parent's verdict: " +
                ", ".join(f"{e['id']} (parent {e.get('parent')})" for e in waiting) + "."]
    return "\n".join(out) + "\n"


def one_line(s):
    return " ".join(str(s or "").split()).replace("|", "/")


def load_steps(path):
    """--steps: a JSON map {step: script}, scripts relative to the file's folder."""
    m = json.loads(Path(path).read_text())
    unknown = set(m) - set(SCRIPTS)
    if unknown:
        sys.exit(f"--steps: unknown step(s) {sorted(unknown)}; the steps are {list(SCRIPTS)}")
    return {k: (Path(path).parent / v).resolve() for k, v in m.items()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--python", help="the pinned venv's python (common/pinned_environment.md)")
    ap.add_argument("--portfolio")
    ap.add_argument("--budget", type=float)
    ap.add_argument("--turns", type=int)
    ap.add_argument("--steps", help="the proof only: a JSON map {step: script} replacing the steps' scripts")
    ap.add_argument("--root", help="the proof only: the folder holding the steps' folders (default reasoning/)")
    a = ap.parse_args(argv)
    if "/" in a.campaign or a.campaign.endswith("_run") or not a.campaign:
        sys.exit("--campaign: a name, without '/' and without '_run' (the folder adds it)")
    if a.budget is not None and a.budget <= 0:
        sys.exit("--budget: a positive number of USD")
    if a.turns is not None and a.turns <= 0:
        sys.exit("--turns: a positive number")
    camp = Campaign(a.campaign, root=Path(a.root).resolve() if a.root else REASONING,
                    scripts=load_steps(a.steps) if a.steps else None, python=sys.executable,
                    portfolio=a.portfolio)
    reason, code = Cycle(camp, budget=a.budget, turns=a.turns).run()
    print(f"campaign {a.campaign}: stopped: {reason}; report: {camp.dir / 'report.md'}")
    return code


if __name__ == "__main__":
    import pinned  # noqa: E402  (common/pinned_environment.md)
    pinned.ensure()
    sys.exit(main())

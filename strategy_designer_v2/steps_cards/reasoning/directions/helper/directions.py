"""Research directions (the reasoning layer's chain; card: ../card.md; reasoning/README.md): the four steps, in order.

  python3 reasoning/directions/helper/directions.py --campaign C --python VENV [--portfolio P] [--budget USD]
          [--turns N] [--seed S] [--model M]

1. Diagnosis (code part of reasoning/diagnosis: its comparisons, `diagnose.run_set` and `facts_md`, unchanged): the
   facts, written in reasoning/diagnosis/C_run/facts.json and facts.md as step 1 writes them; skipped when they exist.
3. Room first (reasoning/room, code; the order of A1, 2026-12-14): the room of every (box, position) pair, pairs.json.
2. Hypotheses (reasoning/hypotheses, one model call): one hypothesis for each pair with room (box and position set by
   code). Called again for the pairs left unwritten. Bounded by `--turns` (calls of step 2; default 3) and `--budget`
   (USD of model calls; a call is not started when the spent USD plus the dearest call so far would pass it).
3. Room (code): the verdict of each open hypothesis, by the same rules and numbers (kept with them).
4. Rank (reasoning/rank, code): what each past find adds (computed once per live portfolio, reused after), the draw
   with seed S (recorded), the directions ranked.
Writes reasoning/directions/C_run/: <H>.json and <H>.theme.txt per research direction (common/direction.md: theme,
target_box, position, information, bar, rank, command), hypotheses.json (the register, rebuilt from the steps' files),
journal.jsonl (one line per step: what, USD, seconds), report.md (the ranked directions first).
It changes nothing that trades and runs no research: each direction is one run_brief call, launched by hand.
"""
import argparse, json, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
STEPS = REASONING.parent
ROOT = STEPS.parents[1]
for _p in (STEPS / "common", REASONING / "diagnosis" / "helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
from lib import write_atomic, utc_now  # noqa: E402

LIVE = ROOT / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json"
HYPOTHESIZE = REASONING / "hypotheses" / "helper" / "hypothesize.py"
ROOM = REASONING / "room" / "helper" / "room.py"
RANK = REASONING / "rank" / "helper" / "rank.py"
RUN_BRIEF = "strategy_designer_v2/steps_cards/orchestration/run_brief/helper/run_brief.py"
POSITION_WORDS = {   # common/hypothesis.md, "Its position", in plain words for a brief
    "both ways": "a strategy that earns both during the portfolio's deepest falls and the rest of the time",
    "rise without cost": "a strategy that earns the rest of the time and stays out of the portfolio's deepest falls",
    "rise with cost": "a strategy that earns the rest of the time more than it loses during the portfolio's deepest falls",
    "hedge": "a strategy that earns during the portfolio's deepest falls, more than it costs the rest of the time",
}


def rel(p):
    try:
        return str(Path(p).relative_to(ROOT))
    except ValueError:
        return str(p)


class Chain:
    def __init__(self, campaign, python, portfolio=LIVE, model=None):
        self.c, self.python, self.portfolio, self.model = campaign, python, Path(portfolio), model
        self.dir = STEP / f"{campaign}_run"
        self.dir.mkdir(parents=True, exist_ok=True)
        self.journal = self.dir / "journal.jsonl"

    def log(self, step, what, usd=0.0, seconds=0.0, **extra):
        line = {"at": utc_now(), "step": step, "what": what, "usd": round(usd, 4), "seconds": round(seconds, 1), **extra}
        with self.journal.open("a") as f:
            f.write(json.dumps(line, ensure_ascii=False) + "\n")
        print(f"[{step}] {what} ({usd:.4f} USD, {seconds:.0f} s)", flush=True)

    def run(self, cmd):
        p = subprocess.run([self.python, *map(str, cmd)], capture_output=True, text=True)
        if p.returncode != 0:
            raise RuntimeError((p.stderr or p.stdout).strip()[-800:])
        return p

    # 1. the facts
    def facts(self):
        d = REASONING / "diagnosis" / f"{self.c}_run"
        if (d / "facts.json").exists():
            self.log("1 diagnosis", "facts already written: reused")
            return
        t0 = time.time()
        self.run([REASONING / "diagnosis" / "helper" / "facts.py", "--campaign", self.c, "--portfolio", self.portfolio])
        self.log("1 diagnosis", "facts written (16 comparisons, code)", seconds=time.time() - t0)

    # 3 first: the room of every pair (A1)
    def pairs(self):
        t0 = time.time()
        self.run([ROOM, "--campaign", self.c, "--portfolio", self.portfolio, "--pairs"])
        ps = json.loads((REASONING / "room" / f"{self.c}_run" / "pairs.json").read_text())["pairs"]
        self.log("3 room (pairs)", f"{sum(x['room'] for x in ps)} of {len(ps)} pairs with room", seconds=time.time() - t0)
        return ps

    # 2. hypotheses
    def hypotheses(self):
        t0 = time.time()
        self.run([HYPOTHESIZE, "--campaign", self.c] + (["--model", self.model] if self.model else []))
        calls = sorted((REASONING / "hypotheses" / f"{self.c}_run").glob("call_*.json"), key=lambda p: int(p.stem.split("_")[1]))
        rec = json.loads(calls[-1].read_text())
        self.log("2 hypotheses", f"turn {rec['turn']}: {len(rec['places_given'])} places given, {len(rec['written'])} "
                 f"written, {len(rec['set_aside'])} set aside", rec["cost"], time.time() - t0, written=rec["written"])
        return rec

    # 3. room
    def room(self):
        t0 = time.time()
        self.run([ROOM, "--campaign", self.c, "--portfolio", self.portfolio])
        vs = self.verdicts()
        self.log("3 room", f"{len(vs)} verdicts so far: {sum(v['room'] for v in vs)} with room, "
                 f"{sum(not v['room'] for v in vs)} without", seconds=time.time() - t0)
        return vs

    def calls(self):
        d = REASONING / "hypotheses" / f"{self.c}_run"
        return [json.loads(p.read_text()) for p in d.glob("call_*.json")] if d.exists() else []

    def verdicts(self):
        d = REASONING / "room" / f"{self.c}_run"
        return [json.loads(p.read_text()) for p in sorted(d.glob("H[0-9]*.json"))]

    def hypotheses_written(self):
        d = REASONING / "hypotheses" / f"{self.c}_run"
        return [json.loads(p.read_text()) for p in sorted(d.glob("H[0-9]*.json"))]

    def places_left(self):
        """The pairs with room with no hypothesis yet."""
        f = REASONING / "room" / f"{self.c}_run" / "pairs.json"
        taken = {(h["box"], h["position"]) for h in self.hypotheses_written()}
        return [x for x in json.loads(f.read_text())["pairs"] if x["room"] and (x["box"], x["position"]) not in taken]

    # 4. rank
    def rank(self, seed):
        t0 = time.time()
        import importlib.util
        spec = importlib.util.spec_from_file_location("rank", RANK)
        rk = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(rk)
        if not rk.gains_path(self.portfolio).exists():
            self.run([RANK, "gains", "--portfolio", self.portfolio])
            self.log("4 rank", "what each past find adds: judged on the live portfolio", seconds=time.time() - t0)
            t0 = time.time()
        self.run([RANK, "rank", "--campaign", self.c, "--portfolio", self.portfolio] + (["--seed", seed] if seed is not None else []))
        out = json.loads((REASONING / "rank" / f"{self.c}_run" / "ranking.json").read_text())
        self.log("4 rank", f"seed {out['seed']}: {len(out['directions'])} directions ranked", seconds=time.time() - t0,
                 seed=out["seed"])
        return out


def theme_text(h, v):
    """The theme for run_brief (common/direction.md): the market behaviour (its theory, why, what would prove it
    wrong), the information it reads, what the portfolio needs from the strategy (its position), and where the
    portfolio stands in the box (the bar, measured by step 3)."""
    t = " ".join(str(h.get("behaviour") or "").split())
    t += f" The information it reads: {h.get('information')}." if h.get("information") else ""
    t += f" What the portfolio needs: {POSITION_WORDS[h['position']]}."
    t += f" {v['bar']}" if v.get("bar") else ""
    return t


def command(campaign, hid, box, theme_file):
    return (f'python3 {RUN_BRIEF} --run {campaign}_{hid.lower()}_run --python VENV_PYTHON --theme "$(cat {rel(theme_file)})" '
            f'--data-use 2 --target-box "{box}"')


def write_directions(ch, ranking):
    hs = {h["id"]: h for h in ch.hypotheses_written()}
    vs = {v["hypothesis"]: v for v in ch.verdicts()}
    d = ch.dir
    out = []
    for r in ranking["directions"]:
        hid = r["hypothesis"]
        h, v = hs[hid], vs[hid]
        tf = d / f"{hid}.theme.txt"
        theme = theme_text(h, v)
        write_atomic(tf, theme + "\n")
        rec = {"hypothesis": hid, "parent": h.get("parent"), "statement": h["statement"], "theme": theme,
               "target_box": h["box"], "position": h["position"], "information": h["information"], "bar": v["bar"],
               "rank": r["rank"], "expected_gain_draw": r["expected_gain_draw"], "chance_draw": r["chance_draw"],
               "gain_draw": r["gain_draw"], "seed": ranking["seed"],
               "evidence": {"hypothesis": rel(REASONING / "hypotheses" / f"{ch.c}_run" / f"{hid}.json"),
                            "room": rel(REASONING / "room" / f"{ch.c}_run" / f"{hid}.json"),
                            "ranking": rel(REASONING / "rank" / f"{ch.c}_run" / "ranking.json")},
               "command": command(ch.c, hid, h["box"], tf)}
        write_atomic(d / f"{hid}.json", json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
        out.append(rec)
    return out


def register(ch):
    """hypotheses.json: every hypothesis with its state (common/hypothesis.md, `status`), from the steps' files."""
    vs = {v["hypothesis"]: v for v in ch.verdicts()}
    dirs = {p.stem for p in ch.dir.glob("H[0-9]*.json")}
    rows = []
    for h in ch.hypotheses_written():
        s = h["status"]
        if h["id"] in vs:
            s = "research direction" if h["id"] in dirs else vs[h["id"]]["verdict"]
        rows.append({**h, "status": s})
    write_atomic(ch.dir / "hypotheses.json", json.dumps({"hypotheses": rows}, indent=1, ensure_ascii=False) + "\n")
    return rows


def report(ch, dirs, rows, reason, ranking):
    usd = sum(json.loads(x)["usd"] for x in ch.journal.read_text().splitlines())
    out = [f"# Research directions, campaign {ch.c}", "",
           f"Portfolio: `{rel(ch.portfolio)}`. Written {utc_now()}. Stopped: {reason}. Model calls: {usd:.4f} USD. "
           f"Seed of the draw: {ranking['seed'] if ranking else 'none'}.", "",
           "## The research directions, ranked (expected gain drawn: chance x what a find adds, in points)", ""]
    if dirs:
        out += ["| Rank | Hypothesis | Box | Position | Expected gain (draw) | Chance | Gain drawn | Bar |", "|---|---|---|---|---|---|---|---|"]
        out += [f"| {d['rank']} | {d['hypothesis']} | {d['target_box']} | {d['position']} | {d['expected_gain_draw']:+.3f} | "
                f"{d['chance_draw']:.3f} | {d['gain_draw']:+.2f} | {d['bar']} |" for d in dirs]
        out += ["", "The commands (`VENV_PYTHON`: the pinned venv):", ""]
        out += [f"{d['rank']}. `{d['command']}`" for d in dirs]
    else:
        out.append("None.")
    out += ["", "## Every hypothesis", "", "| Id | Parent | Position | Box | Status | Statement |", "|---|---|---|---|---|---|"]
    out += [f"| {h['id']} | {h.get('parent') or ''} | {h['position']} | {h['box']} | {h['status']} | {h['statement']} |" for h in rows]
    if ranking:
        out += ["", "## The draw, by box", "", "| Box | Tried | Finds | Chance drawn | Gain drawn (from) | Expected |", "|---|---|---|---|---|---|"]
        out += [f"| {b} | {ranking['draws'][b]['tried']} | {ranking['draws'][b]['finds']} | {ranking['draws'][b]['chance']:.3f} | "
                f"{ranking['draws'][b]['gain']:+.2f} ({ranking['draws'][b]['gain_from']}) | {ranking['draws'][b]['expected']:+.3f} |"
                for b in ranking["boxes_ranked"]]
    write_atomic(ch.dir / "report.md", "\n".join(out) + "\n")


def spent(ch):
    return sum(json.loads(x)["usd"] for x in ch.journal.read_text().splitlines()) if ch.journal.exists() else 0.0


def steps_3_2_3(ch, turns, budget):
    """Step 3 on every pair first (A1), then step 2 until every pair with room has its hypothesis, the turn count
    (calls of step 2) or the budget (a call is not started when the USD spent plus the dearest call so far would pass
    it); then step 3's verdict of each hypothesis. Returns why step 2 stopped."""
    ch.pairs()
    calls = ch.calls()
    dearest = max([c["cost"] for c in calls], default=0.0)
    turn = len(calls)
    reason = ""
    while True:
        if not ch.places_left():
            reason = "every pair with room has its hypothesis"
            break
        if turn >= turns:
            reason = f"turn count reached ({turns}); {len(ch.places_left())} pairs with room left unwritten"
            break
        if budget is not None and spent(ch) + dearest > budget:
            reason = f"budget: {spent(ch):.4f} USD spent, the next call could pass {budget} USD"
            break
        rec = ch.hypotheses()
        dearest = max(dearest, rec["cost"])
        turn += 1
    ch.room()
    return reason


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--python")
    ap.add_argument("--portfolio", default=str(LIVE))
    ap.add_argument("--budget", type=float)
    ap.add_argument("--turns", type=int, default=3)
    ap.add_argument("--seed", type=int)
    ap.add_argument("--model")
    a = ap.parse_args(argv)
    ch = Chain(a.campaign, sys.executable, a.portfolio, a.model)
    ch.facts()
    reason = steps_3_2_3(ch, a.turns, a.budget)
    ranking = ch.rank(a.seed) if any(v["room"] for v in ch.verdicts()) else None
    dirs = write_directions(ch, ranking) if ranking else []
    rows = register(ch)
    report(ch, dirs, rows, reason, ranking)
    ch.log("directions", f"{len(dirs)} research directions written; stopped: {reason}")
    print(f"directions {a.campaign}: {len(dirs)} ranked; {spent(ch):.4f} USD; report: {rel(ch.dir / 'report.md')}")
    return dirs


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()

"""Rank (the reasoning layer's step 4; card: ../card.md; the rule: common/reasoning_cycle.md, "The research directions,
ranked"). Code only, no model call.

  VENV reasoning/rank/helper/rank.py gains [--portfolio P] [--jobs N]        what each past find adds (judge), once per live portfolio
  VENV reasoning/rank/helper/rank.py rank --campaign C [--seed S] [--portfolio P]
  VENV reasoning/rank/helper/rank.py mean-ranks --campaign C [--draws 1000] [--seed S]

- **An idea tried**: an idea with a step 5 verdict and a config (orchestration/portfolio_analysis `tried_ideas`),
  placed by rule 1 of the portfolio creation (A5, 2026-12-14): `combine.boxes_of` on `update.cells`, the boxes where
  its book's common record holds positions. Ideas not in the register, or with no box, are not placed (counted apart).
- **A find**: a tried idea found real (verdict `confirmed`) and paying: its book is a candidate of the last portfolio
  version (`update.last_list`, the register's candidates, as `failed_tries` reads them).
- **What a find adds**: the judge (reasoning/judge/helper/judge.py) on the live portfolio, the portfolio with the find
  against without it: the smaller of its two gains in the return at the accepted fall (all years, from 2022), in
  points. A find not held: the judge's `add` (with = its row, without = `none`). A find the live portfolio already
  holds: the judge's `remove` read the other way (with = `none`, without = its row): the same measure, with and without.
- **The chance** (A6, 2026-12-14): the overall rate (finds + 1) / (tried + 2) over **all** tried ideas (A3, Laplace),
  the same for every box: one value drawn per campaign from Beta(finds + 1, tried - finds + 1). Its two counts from the
  same population: a try is placed only when its book is in the register, every find is, so per-box counts would mix
  two populations; until every tried idea carries its rule-1 boxes, the chance is not per box.
- **The draw** (Thompson sampling): the chance drawn once; then for each box, in the twelve boxes' fixed order, one past
  gain of the box drawn at random (a box with none: of every box's finds); expected gain = chance x gain. The directions
  (step 3's verdicts with room) are ranked by their box's draw, highest first; ties to the oldest hypothesis.
  The seed is recorded with every input, so a ranking can be reproduced exactly.
Writes rank/gains/<portfolio>_<sha12>.json (the gains table; the judge's raw results under rank/gains/results/, not
committed), rank/C_run/ranking.json (inputs, seed, draws, ranked directions), rank/C_run/mean_ranks.json.

Why this cannot leak: a reading of finished records and verdicts after the fact; nothing here is read by a strategy.
"""
import argparse, hashlib, json, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
STEP = HERE.parent
REASONING = STEP.parent
STEPS = REASONING.parent
ROOT = STEPS.parents[1]
for _p in (STEPS / "common", STEPS / "orchestration" / "combine" / "helper",
           STEPS / "orchestration" / "portfolio_analysis" / "helper"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
from lib import write_atomic, utc_now  # noqa: E402

JUDGE = REASONING / "judge" / "helper" / "judge.py"
ROOM = REASONING / "room"
GAINS = STEP / "gains"
LIVE = ROOT / "trading-bot" / "portfolios" / "v8_24coins" / "portfolio.json"


def boxes():
    """The twelve boxes, in the map's fixed order (common/target_box.py BOXES)."""
    import target_box as TB
    return [f"{p}, {s}" for p, s in TB.BOXES]


# ---------- the history: tried, finds ----------

def rule1_placement(keys):
    """{key: [box names]} by rule 1 of the portfolio creation (A5, 2026-12-14): `combine.boxes_of` on `update.cells`
    (boxes.table on the book's common record: the boxes where it holds positions, presence >= boxes.PLACE). Keys not
    in the register (books.json) are left out; a book with no record or no box gets []. Returns (placement, the keys
    not in the register)."""
    import combine as cb
    import update
    rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
    keys = sorted(set(keys))
    in_reg = [k for k in keys if k in rows]
    got = cb.boxes_of(update.cells(rows, in_reg)) if in_reg else {}
    return {k: [f"{p}, {s}" for p, s in got.get(k, [])] for k in in_reg}, [k for k in keys if k not in rows]


def placed(tried, placement):
    """{box: [tried ideas placed in it]} by rule 1 (`placement`: {key: [box names]}, `rule1_placement`); and the ideas
    not placed (not in the register, or no box)."""
    out = {b: [] for b in boxes()}
    apart = []
    for x in tried:
        bs = placement.get(key_of(x)) or []
        for b in bs:
            out[b].append(x)
        if not bs:
            apart.append(x)
    return out, apart


def key_of(x):
    return f"{x['run']}__{x['id']}"


def is_find(x, candidates):
    return x.get("verdict") == "confirmed" and key_of(x) in candidates


def history(tried, candidates, placement, not_in_register=()):
    """Per box (rule-1 placed): tried, finds (their keys); over all tried ideas (placed or not: A6, one population):
    tried, finds and the overall rate (finds + 1) / (tried + 2) (Laplace's rule of succession, A3: defined before any
    find); the ideas not placed, and why."""
    by_box, apart = placed(tried, placement)
    rows = {b: {"tried": len(xs), "finds": sorted(key_of(x) for x in xs if is_find(x, candidates))} for b, xs in by_box.items()}
    t = len(tried)
    f = sum(is_find(x, candidates) for x in tried)
    nir = set(not_in_register)
    return {"boxes": rows, "tried": t, "finds": f, "overall_rate": (f + 1) / (t + 2),
            "placements": sum(v["tried"] for v in rows.values()),
            "find_placements": sum(len(v["finds"]) for v in rows.values()),
            "ideas": len(tried), "placed_ideas": len(tried) - len(apart),
            "not_placed": len(apart), "not_placed_finds": sum(is_find(x, candidates) for x in apart),
            "not_in_register": sum(key_of(x) in nir for x in apart),
            "in_register_no_box": sum(key_of(x) not in nir for x in apart)}


def verdict_dates():
    """{(run, plan id): when its step 5 verdict was written} (UTC): the time of the step 5 line of its run's journal
    (orchestration/run_idea/<run>/journal.jsonl, `step5_verdict`). A verdict with no such line has no date."""
    out = {}
    for f in sorted((STEPS / "orchestration" / "run_idea").glob("*/journal.jsonl")):
        for line in f.read_text().splitlines():
            try:
                j = json.loads(line)
            except ValueError:
                continue
            if str(j.get("step", "")).startswith("step5") and j.get("backtest") and j.get("at"):
                out.setdefault((j.get("run") or f.parent.name, j["backtest"]), j["at"])
    return out


def version_before(until):
    """(the last version made before `until`, its candidates): the register as it stood then."""
    import update
    best = (None, None)
    for v in update.versions():
        f = update.PORTFOLIOS / v / "portfolio.json"
        p = json.loads(f.read_text()) if f.exists() else {}
        if "candidates" in p and p.get("made_utc", "") <= until:
            best = (v, p["candidates"])
    return best


def read_history(until=None):
    """The history the rank reads: every tried idea and the last version's candidates; with `until` (an ISO date-time,
    UTC), only the verdicts that entered the repository before it and the candidates of the last version made before it
    (the history as it stood then: the out-of-time test)."""
    import analyse_portfolio
    import update
    tried = analyse_portfolio.tried_ideas(STEPS)
    if until:
        v, candidates = version_before(until)
        dates = verdict_dates()
        undated = sum((x["run"], x["id"]) not in dates for x in tried)
        tried = [x for x in tried if (dates.get((x["run"], x["id"])) or "9999") <= until]
    else:
        v, candidates, _ = update.last_list()
    placement, nir = rule1_placement([key_of(x) for x in tried])
    h = history(tried, set(candidates or []), placement, nir)
    h["version"], h["candidates"], h["until"] = v, len(candidates or []), until
    if until:
        h["undated_left_out"] = undated
    return h


# ---------- what a find adds (the judge) ----------

def sha12(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:12]


def gains_path(portfolio):
    return GAINS / f"{Path(portfolio).parent.name}_{sha12(portfolio)}.json"


def gain_of(res, kind):
    """(gain in points, its two parts): with minus without, the smaller of all years and from 2022."""
    none, row = res["rows"][0], res["rows"][1]
    with_, without = (row, none) if kind == "add" else (none, row)
    g_all = 100 * (with_["yearly_accepted_all"] - without["yearly_accepted_all"])
    g_judge = 100 * (with_["yearly_accepted_judge"] - without["yearly_accepted_judge"])
    return min(g_all, g_judge), round(g_all, 4), round(g_judge, 4)


def judge_find(key, held, portfolio, python):
    """One find through the judge (a subprocess: the judge's own CLI and frame)."""
    kind = "remove" if key in held else "add"
    change = {"kind": kind, "portfolio": str(portfolio), "strategies": [key] if kind == "remove" else None,
              "modifier": None, "candidate": key if kind == "add" else None}
    out_dir = GAINS / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    cf, rf = out_dir / f"{key}.change.json", out_dir / f"{key}.json"
    cf.write_text(json.dumps(change, indent=1))
    t0 = time.time()
    p = subprocess.run([python, str(JUDGE), str(cf), "--out", str(rf)], capture_output=True, text=True)
    if p.returncode != 0 or not rf.exists():
        return {"key": key, "kind": kind, "error": (p.stderr or p.stdout or f"exit {p.returncode}").strip()[-400:],
                "seconds": round(time.time() - t0, 1)}
    res = json.loads(rf.read_text())
    g, g_all, g_judge = gain_of(res, kind)
    row = res["rows"][1]
    return {"key": key, "kind": kind, "gain": round(g, 4), "gain_all": g_all, "gain_from_2022": g_judge,
            "verdict": res["verdict"], "none_all": res["rows"][0]["yearly_accepted_all"],
            "none_judge": res["rows"][0]["yearly_accepted_judge"], "row_all": row["yearly_accepted_all"],
            "row_judge": row["yearly_accepted_judge"], "weight": (row.get("weights") or {}).get(__import__("portfolio_book").short(key)),
            "seconds": round(time.time() - t0, 1)}


def compute_gains(portfolio, jobs=3, python=sys.executable, keys=None):
    """The gains table: every placed find of the history judged on the portfolio (kept, with each one's numbers)."""
    h = read_history()
    finds = sorted({k for b in h["boxes"].values() for k in b["finds"]}) if keys is None else sorted(keys)
    held = held_keys(portfolio)
    f = gains_path(portfolio)
    old = json.loads(f.read_text()) if f.exists() else {"finds": {}}
    todo = [k for k in finds if k not in old["finds"] or "error" in old["finds"][k]]
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=jobs) as ex:
        for r in ex.map(lambda k: judge_find(k, held, portfolio, python), todo):
            old["finds"][r["key"]] = r
            print(f"  {r['key']}: {r.get('gain', r.get('error'))}", flush=True)
    out = {"portfolio": str(portfolio), "portfolio_sha12": sha12(portfolio), "written": utc_now(),
           "version": h["version"], "candidates": h["candidates"], "held": sorted(held),
           "finds": {k: old["finds"][k] for k in sorted(old["finds"])}, "seconds": round(time.time() - t0, 1)}
    GAINS.mkdir(parents=True, exist_ok=True)
    write_atomic(f, json.dumps(out, indent=1) + "\n")
    return out


def held_keys(portfolio):
    """The live portfolio's strategies (their register keys), as portfolio_book reads its weights."""
    import portfolio_book  # noqa: F401  (puts the backtest module on the path, as Book does)
    import backtest as bt
    p = json.loads(Path(portfolio).read_text())
    coins = [c[:-3] for c in p["coins"]]
    _, w = bt.coin_days(p["research_version"], coins)
    return set(w)                     # the keys the judge reads as held (judge.py: `keys = list(B.weights)`)


# ---------- the draw ----------

def box_gains(h, gains):
    """{box: [the gains of its finds judged]}, and every box's finds' gains (each find once)."""
    g = {k: v["gain"] for k, v in gains["finds"].items() if "gain" in v}
    per = {b: [g[k] for k in v["finds"] if k in g] for b, v in h["boxes"].items()}
    every = [g[k] for k in sorted({k for v in h["boxes"].values() for k in v["finds"]}) if k in g]
    return per, every


def draw(h, per, every, rng):
    """The chance drawn once (A6: the overall rate's range, Beta(finds + 1, tried - finds + 1) over all tried ideas),
    then one gain per box, in the fixed order (common/reasoning_cycle.md): {box: {chance, gain, expected}}."""
    a, c = h["finds"] + 1, h["tried"] - h["finds"] + 1
    p = float(rng.beta(a, c))
    out = {}
    for b in boxes():
        t, f = h["boxes"][b]["tried"], len(h["boxes"][b]["finds"])
        pool, source = (per[b], "the box's finds") if per[b] else (every, "every box's finds")
        g = float(pool[int(rng.integers(len(pool)))]) if pool else 0.0
        out[b] = {"tried": t, "finds": f, "beta": [a, c], "chance": round(p, 6),
                  "gain": round(g, 4), "gain_from": source, "expected": round(p * g, 6)}
    return out


def order(directions, draws):
    """The directions by their box's draw, highest first; ties to the oldest hypothesis."""
    return sorted(directions, key=lambda d: (-draws[d["box"]]["expected"], d["hypothesis"]))


def box_order(draws):
    return sorted(draws, key=lambda b: (-draws[b]["expected"], boxes().index(b)))


def mean_ranks(h, per, every, n, seed):
    """Each box's mean rank among the twelve over n draws (seeds seed .. seed + n - 1)."""
    tot = {b: 0 for b in boxes()}
    for i in range(n):
        d = draw(h, per, every, np.random.default_rng(seed + i))
        for k, b in enumerate(box_order(d), 1):
            tot[b] += k
    return {b: round(tot[b] / n, 3) for b in boxes()}


def directions_of(campaign):
    """Step 3's verdicts with room (room/C_run/H*.json)."""
    d = ROOM / f"{campaign}_run"
    out = []
    for p in sorted(d.glob("H[0-9]*.json")) if d.exists() else []:
        v = json.loads(p.read_text())
        if v.get("room"):
            out.append({"hypothesis": v["hypothesis"], "box": v["box"], "position": v["position"], "bar": v.get("bar")})
    return out


def load_gains(portfolio):
    f = gains_path(portfolio)
    if not f.exists():
        sys.exit(f"{f} not found: compute what each find adds first (rank.py gains --portfolio {portfolio})")
    return json.loads(f.read_text()), f


def rank(campaign, seed=None, portfolio=LIVE, until=None):
    seed = int(time.time() * 1000) % (2 ** 31) if seed is None else int(seed)
    gains, gf = load_gains(portfolio)
    h = read_history(until)
    per, every = box_gains(h, gains)
    draws = draw(h, per, every, np.random.default_rng(seed))
    dirs = order(directions_of(campaign), draws)
    for k, d in enumerate(dirs, 1):
        d.update(rank=k, expected_gain_draw=draws[d["box"]]["expected"], chance_draw=draws[d["box"]]["chance"],
                 gain_draw=draws[d["box"]]["gain"])
    out = {"campaign": campaign, "written": utc_now(), "seed": seed,
           "inputs": {"history": h, "gains_file": str(gf.relative_to(ROOT)), "gains_by_box": per,
                      "gains_every_box": every},
           "draws": draws, "boxes_ranked": box_order(draws), "directions": dirs}
    run = STEP / f"{campaign}_run"
    run.mkdir(parents=True, exist_ok=True)
    write_atomic(run / "ranking.json", json.dumps(out, indent=1) + "\n")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("what", choices=("gains", "rank", "mean-ranks"))
    ap.add_argument("--campaign")
    ap.add_argument("--portfolio", default=str(LIVE))
    ap.add_argument("--seed", type=int)
    ap.add_argument("--draws", type=int, default=1000)
    ap.add_argument("--jobs", type=int, default=3)
    ap.add_argument("--until", help="the history as it stood before this UTC date-time (the out-of-time test)")
    a = ap.parse_args(argv)
    if a.what == "gains":
        g = compute_gains(a.portfolio, a.jobs)
        ok = [v for v in g["finds"].values() if "gain" in v]
        print(f"gains: {len(ok)} finds judged, {len(g['finds']) - len(ok)} failed; {g['seconds']} s")
        return g
    if not a.campaign:
        sys.exit("--campaign is needed")
    if a.what == "rank":
        out = rank(a.campaign, a.seed, a.portfolio, a.until)
        print(f"rank {a.campaign}: seed {out['seed']}; {len(out['directions'])} directions; boxes: "
              + "; ".join(f"{b} {out['draws'][b]['expected']:+.3f}" for b in out["boxes_ranked"][:4]) + " ...")
        return out
    gains, _ = load_gains(a.portfolio)
    h = read_history(a.until)
    per, every = box_gains(h, gains)
    seed = 0 if a.seed is None else a.seed
    m = mean_ranks(h, per, every, a.draws, seed)
    run = STEP / f"{a.campaign}_run"
    run.mkdir(parents=True, exist_ok=True)
    out = {"draws": a.draws, "seeds": [seed, seed + a.draws - 1], "until": a.until, "mean_rank": m,
           "gains_by_box": per, "history": {b: {"tried": v["tried"], "finds": len(v["finds"])} for b, v in h["boxes"].items()}}
    write_atomic(run / "mean_ranks.json", json.dumps(out, indent=1) + "\n")
    for b in sorted(m, key=m.get):
        print(f"  {m[b]:6.2f}  {b}  gains {per[b]}")
    return out


if __name__ == "__main__":
    import pinned                       # the pinned environment (common/pinned_environment.md)
    pinned.ensure()
    main()

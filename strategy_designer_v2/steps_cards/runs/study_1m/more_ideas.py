"""What would more research bring? The replay without hindsight, its rule unchanged, on a random part of the ideas it may choose from.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/more_ideas.py run | read
RULES, written before any result (2026-12-23):
- Pool: the replay's own 229 books. Families (one first idea and all its descendants) are drawn, a quarter or half of them, 6 draws each (seeds 1 to 6);
  a family is kept whole, as research finds it. The full pool is the committed replay.
- Each draw's replay is priced as the others: 9.5 bps x 0.82 of the trades, funding, spot prices (the pool has no joined record).
- Read: the middle Sharpe of the draws at a quarter, half, all. From half to all = what the last doubling of ideas brought: over 0.2 from 2018-09:
  research is still the way to earn more; under 0.1: the portfolio is near what this kind of idea can give, and the next hour goes elsewhere.
- Expected: quarter 1.5, half 1.9, all 2.2: each doubling brings less. It chooses no idea and no rule; 2022 on is shown, not used to decide.
- ADDED 2026-12-23 after reading the draws (1.45, 1.79, 2.38), before this result: `dates`, the pool as it stood on 3 dates (11-25: 140 books, 11-30: 171,
  12-10: 200; all: 229). A random half takes away found bets of every age; this says whether RECENT research still brings. Read: from 11-30 to today
  (59 to 97 families) over +0.2 Sharpe: research as it runs still pays; under +0.1: more of the same repeats what we hold, and research must look elsewhere.
Why this can't leak: as the replay: step k reads windows 1 to k; the draws are random."""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); OUT = HERE / "more_ideas"
import capacity as cp, replay_days as rd, traded as T
from replay_days import jr, STEPS
def held_days(held, B):
    alls = sorted(k for k, r in jr.ROWS.items() if jr.up.has_common_record(r)); W = json.loads((STEPS / "04_backtest/windows/research_2016.json").read_text()); l = []
    jr._dw = pd.Series({d: i + 1 for i, w in enumerate(W) for d in pd.date_range(w["test"]["start"], w["test"]["end"])})
    for k, hs in held.items():
        if not hs: continue
        w = jr.weights(hs, None, "erc", frozenset(range(1, int(k) + 1)), alls); a, z = W[int(k)]["test"]["start"], W[int(k)]["test"]["end"]
        l.append(pd.concat([B[h][(B[h].index.get_level_values(0) >= a) & (B[h].index.get_level_values(0) <= z)].fillna(0) * v for h, v in w.items()]).groupby(level=[0, 1]).sum())
    x = pd.concat(l).sort_index(); x.columns = ["r", "p", "t"]; return x
if __name__ == "__main__":
    ref = json.loads((STEPS / "orchestration/combine/portfolios/v28/honest.json").read_text()); keys = jr.universe(ref["made_before"]); fam = {k: k.split(".")[0].split("_1d")[0].split("_4h")[0].split("_1h")[0] for k in keys}; F = sorted(set(fam.values())); OUT.mkdir(exist_ok=True)
    if sys.argv[1] == "run":
        print("books", len(keys), "families", len(F), flush=True)
        for seed in range(1, 7):
            for q in (.25, .5):
                f = OUT / f"{int(100*q)}_{seed}.json"
                if f.exists(): continue
                pick = set(np.random.default_rng(seed).permutation(F)[:round(q * len(F))]); ks = [k for k in keys if fam[k] in pick]; r = jr.judge(["distinct_bets"], ks, workers=3); r = r[0] if isinstance(r, tuple) else r
                f.write_text(json.dumps({"books": len(ks), "seconds": r["seconds"], "sharpe": r["rules"]["distinct_bets"]["figures"]["2018-2026"]["sharpe"], "held": r["rules"]["distinct_bets"]["held_by_step"]}, default=str)); print(q, seed, len(ks), r["seconds"], flush=True)
    elif sys.argv[1] == "dates":
        for d in ("2026-11-25", "2026-11-30", "2026-12-10"):
            ks = jr.universe(d); r = jr.judge(["distinct_bets"], ks, workers=3); r = r[0] if isinstance(r, tuple) else r; (OUT / f"date_{d}.json").write_text(json.dumps({"books": len(ks), "held": r["rules"]["distinct_bets"]["held_by_step"]}, default=str)); print(d, len(ks), r["seconds"], flush=True)
        R = {d: json.loads((OUT / f"date_{d}.json").read_text()) for d in ("2026-11-25", "2026-11-30", "2026-12-10")}; names = sorted({h for r in R.values() for v in r["held"].values() for h in v})
        with ProcessPoolExecutor(3) as ex: B = dict(ex.map(rd.one, names, chunksize=2))
        days = {d: T.priced(held_days(r["held"], B).assign(bar="x").set_index("bar", append=True)) for d, r in R.items()} | {"today": T.priced(rd.load().assign(bar="x").set_index("bar", append=True))}; a = max(d.index.min() for d in days.values()); sh = lambda z: round(float(z.mean() / z.std() * 365 ** .5), 2)
        out = {n: {"books": R.get(n, {}).get("books", len(keys)), "sharpe": sh(d[a:]), "to 2021": sh(d[a:"2021"]), "from 2022": sh(d["2022":]), "from 2025": sh(d["2025":]), "a year from 2022": float(cp.show(d["2022":] * cp.at20(lambda s: d["2022":] * s))["yearly"])} for n, d in days.items()}
        i = np.random.default_rng(1).integers(0, 200, (4000, 200)); X = pd.concat(days, axis=1)[a:].fillna(0); wk = X.resample("14D").sum(); i = np.random.default_rng(1).integers(0, len(wk), (4000, len(wk))); f = lambda c: (lambda v: v.mean(1) / v.std(1) * (365 / 14) ** .5)(wk[c].to_numpy()[i])
        out["today minus 11-30: 1 draw in 10 below, above"] = [round(float(np.quantile(f("today") - f("2026-11-30"), q)), 2) for q in (.1, .9)]; print("from", a, json.dumps(out, indent=1)); (HERE / "more_ideas_dates.json").write_text(json.dumps(out, indent=1) + "\n")
    else:
        R = {f.stem: json.loads(f.read_text()) for f in sorted(OUT.glob("*_*.json"))}; names = sorted({h for r in R.values() for v in r["held"].values() for h in v})
        with ProcessPoolExecutor(3) as ex: B = dict(ex.map(rd.one, names, chunksize=2))
        days = {n: T.priced(held_days(r["held"], B).assign(bar="x").set_index("bar", append=True)) for n, r in R.items()} | {"100_0": T.priced(rd.load().assign(bar="x").set_index("bar", append=True))}
        a = max(d.index.min() for d in days.values()); sh = lambda z: float(z.mean() / z.std() * 365 ** .5); rows = pd.DataFrame([(int(n.split("_")[0]), R.get(n, {}).get("books", len(keys)), sh(d[a:]), sh(d["2022":]), sh(d["2025":]), cp.show(d["2022":] * cp.at20(lambda s: d["2022":] * s))["yearly"]) for n, d in days.items()], columns="share books sharpe from2022 from2025 yearly2022".split())
        print("from", a); print(rows.round(2).to_string()); g = rows.groupby("share").median().round(2); print(g); (HERE / "more_ideas.json").write_text(json.dumps({"from": str(a)[:10], "draws": rows.round(2).to_dict("records"), "middle": g.reset_index().to_dict("records")}, indent=1) + "\n")

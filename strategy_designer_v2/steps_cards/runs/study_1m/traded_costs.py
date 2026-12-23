"""The honest figure (traded.py) at each cost of a trade, and at each account size: replay without hindsight from 2022, traded prices, funding.
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/traded_costs.py [ROUNDS]      ROUNDS: the first N rounds of order books only (published: 15)
Costs: bps on the trades the bot sends (82 % of the strategies' own, netting.py), and on all of them. Capacity: capacity.py's rules, the books
sampled so far, plus the same bps on every order so that a 1,000 USD account pays the 9.5 bps really paid. Sized to a 20 % worst fall.
Why this can't leak: costs charged after the fact on finished records; nothing is chosen."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import traded as T, capacity as cp, cross_section as cs
x = T.parts()["joined"].groupby(level=["day", "coin"]).sum(); out = {}
for b in (4, 6, 8, 9.5, 12, 16):
    for n, k in (("sent", T.SENT), ("all", 1)):
        l = T.line(T.priced(x.assign(bar="x").set_index("bar", append=True), b * k)); out[f"{b} bps on {n}"] = {k: l[k] for k in ("yearly", "sharpe", "sharpe from 2025")}; print(b, n, out[f"{b} bps on {n}"])
D, rounds = cp.depth(int(sys.argv[1]) if len(sys.argv) > 1 else None); x["coin"] = x.index.get_level_values("coin").str[:-3]; day = x.index.get_level_values("day"); x["n"] = x.groupby(level="day").r.transform("size")
x["gross"] = x.r + x.t * x.coin.map({c: T.bt.engine_cost(c) for c in x.coin.unique()}); F = cs.funding(pd.date_range(day.min(), day.max()), sorted(x.coin.unique())).stack()
f = F.reindex(pd.MultiIndex.from_arrays([day, x.coin])).to_numpy(); x["f"] = np.where(np.isnan(f), .000237, f); x["t"] *= T.SENT
q = (x.t * 10 * 1000 / x.n).to_numpy(); small = cp.FEE + float(cp.impact(q, x.coin.to_numpy(), D) @ q / q.sum()); cp.FEE += 9.5 - small; print("book samples", rounds, "| model at 1,000 USD:", round(small, 2), "bps, raised to 9.5"); out["book samples"], out["model at 1,000 USD"] = rounds, round(small, 2)
for a in (1000, 10000, 100000, 300000, 1000000, 3000000):
    for p in (1, 6):
        s = cp.at20(lambda s: cp.daily(x, a, s, D, p)); r = cp.show(cp.daily(x, a, s, D, p)); out[f"{a} in {p}"] = {"yearly": float(r["yearly"]), "sharpe": float(r["sharpe"]), "size": round(s, 2), "from 2025": float(r["from 2025"]), "USD won a year": round(a * float(r["yearly"]) / 100)}; print(a, p, out[f"{a} in {p}"])
(HERE / "traded_costs.json").write_text(json.dumps(out, indent=1) + "\n")

"""Iteration 18: the night plan's simplest design: a list fixed with windows 1-18 (to 2021-12-31), judged unchanged on
windows 19-32 (2022-01 to 2026-08).

At 2022-01-01, the pool coins with 365 days of record before it are eligible; each trait on the 365 days before
(iteration 2's traits_at); the better half by each trait is held unchanged to 2026-08 (coins without data on a day
are left out of that day's mean, as always); coin factors measured before 2022. References: all eligible coins (the
present choice's coins then, with the replay coins that had a record), the tested ones among them, 2,000 random halves.

Coins read: the pool (28). Chosen on 2016-2021, judged on 2022-01 to 2026-08.
Why this cannot leak: the list and the coin factors are fixed from data before 2022-01-01; judged after.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import rules

N, G, A = rules.N, rules.G, rules.A
d0, d1 = pd.Timestamp("2022-01-01"), pd.Timestamp("2026-09-01")
tr = rules.traits(d0)
el = [c for c in lib.POOL if c in tr.index]
cf = lib.coin_factors(G, A, d0)
k = len(el) // 2
rng = np.random.default_rng(18)
rand = [lib.measures(lib.portfolio(N, list(rng.choice(el, k, replace=False)), cf, d0, d1)) for _ in range(2000)]
res = {"eligible": el, "all": lib.measures(lib.portfolio(N, el, cf, d0, d1)),
       "tested among them": lib.measures(lib.portfolio(N, [c for c in el if c in lib.POOL_TESTED], cf, d0, d1)),
       "random half, median": {q: round(float(np.median([r[q] for r in rand])), 4) for q in ("sharpe", "at20")}}
print("eligible", len(el), el)
print("all", res["all"], "\ntested", res["tested among them"], "\nrandom half", res["random half, median"])
for key, higher in (("follow", True), ("past", True), ("costS", False), ("volume", True), ("vol", False), ("age", True)):
    s = tr.loc[el, key].dropna().sort_values(ascending=not higher)
    pick = list(s.index[:k])
    m = lib.measures(lib.portfolio(N, pick, cf, d0, d1))
    luck = {q: round(lib.percentile(m[q], [r[q] for r in rand]), 3) for q in ("sharpe", "at20")}
    res[f"best half by {key}"] = {"coins": pick, "m": m, "luck": luck}
    print(f"best half by {key:7s} {m['sharpe']:.2f} / {m['at20']:.3f}  luck {luck['sharpe']:.3f} / {luck['at20']:.3f}  {pick}")
(lib.HERE / "iter18_fixed_split.json").write_text(json.dumps(res, indent=1, default=str))

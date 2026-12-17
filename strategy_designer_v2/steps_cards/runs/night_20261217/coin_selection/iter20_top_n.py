"""Iteration 20: the N most traded coins (a count, as an index of the largest markets), reviewed at every window
start, N = 3 to 14; and the same N by other traits as controls (random, follow, calm, age, past result).

Volume: the median daily traded value of the coin's Kraken market over the 365 days before the review (CFX, AXS left
out: Binance volume). Pools: the tested coins; the pool of 26. Against the present choice and 300 random lists of N.
Per year, the rule against the present choice.

Coins read: the pool (26 of 28). Judged 2022-01 to 2026-08.
Why this cannot leak: traits and coin factors before each review; judged after.
"""
import json
import numpy as np
import cslib as lib
import rules

POOL26 = [c for c in lib.POOL if c not in ("CFX", "AXS")]
res = {}


def top(key, n, higher=True):
    def select(tr, el):
        s = tr.loc[el, key].dropna().sort_values(ascending=not higher)
        return list(s.index[:n])
    return select


for pool_name, pool in (("tested", lib.POOL_TESTED), ("pool 26", POOL26)):
    for key, higher in (("volume", True), ("past", True), ("vol", False), ("follow", True), ("age", True)):
        for n in ((3, 4, 5, 6, 8, 10, 12, 14) if key == "volume" else (4, 6, 9)):
            s, r, p = rules.run(top(key, n, higher), pool=pool, draws=300)
            m = rules.report(s, r)
            name = f"top {n} by {key}, {pool_name}"
            res[name] = {"m": m, "picks": p}
            yrs = " ".join(f"{y}:{v['rule']:+.2f}/{v['tested']:+.2f}" for y, v in m["per_year_sharpe"].items())
            print(f"{name:28s} rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f} (fall {m['rule']['worst_fall']:.3f})  present {m['tested']['sharpe']:.2f} / {m['tested']['at20']:.3f}  "
                  f"random {m['random, median']['sharpe']:.2f} / {m['random, median']['at20']:.3f}  luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}  win {m['windows_rule_above_tested']}  {yrs}", flush=True)
(lib.HERE / "iter20_top_n.json").write_text(json.dumps(res, indent=1, default=str))

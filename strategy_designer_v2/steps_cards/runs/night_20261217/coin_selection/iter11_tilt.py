"""Iteration 11: a tilt instead of a cut. Every coin of the list kept; each coin's money leans on how much it moves with
the market.

At every window start from 2022, each coin of the list gets a weight follow^p (its correlation with the market over the
365 days before), scaled so the list's weights average 1 (the same money in total); its daily return x its coin factor
x its weight; the coins averaged day by day. p = 1 (primary), band 0.5 and 2. Lists: the present choice (the tested
coins eligible at the date), the pool of 28. Luck: the same weights shuffled among the coins at each review (300 draws).
Also a tilt on the cost in Sharpe units (weight 1/costS^p), shown for the operator's question "cost against
diversification".

Coins read: the pool (28). Judged 2022-01 to 2026-08.
Why this cannot leak: weights and coin factors from the 365 days before each review; judged after.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import rules

N, G, A = rules.N, rules.G, rules.A
rng = np.random.default_rng(11)
REV = [(d0, d1, rules.traits(d0), lib.coin_factors(G, A, d0)) for d0, d1 in rules.reviews()]


def tilted(coins, w, cf, d0, d1):
    x = N[(N.index >= d0) & (N.index < d1)][coins]
    x = x * pd.Series({c: cf[c] * w[c] for c in coins})
    return x.mean(axis=1, skipna=True).dropna()


res = {}
for trait, f in (("follow", lambda tr, p: tr.follow.clip(lower=0.05) ** p), ("costS", lambda tr, p: tr.costS.clip(lower=0.05) ** (-p))):
    for pool_name, pool in (("present choice", lib.POOL_TESTED), ("pool 28", lib.POOL)):
        for p in (0.5, 1, 2):
            parts, flat, rand = [], [], [[] for _ in range(300)]
            for d0, d1, tr, cf in REV:
                el = [c for c in pool if c in tr.index]
                w = f(tr.loc[el], p)
                w = w / w.mean()
                parts.append(tilted(el, w, cf, d0, d1))
                flat.append(tilted(el, pd.Series(1.0, index=el), cf, d0, d1))
                for i in range(300):
                    ws = pd.Series(rng.permutation(w.values), index=el)
                    rand[i].append(tilted(el, ws, cf, d0, d1))
            m, m0 = lib.measures(lib.chain(parts)), lib.measures(lib.chain(flat))
            rm = [lib.measures(lib.chain(r)) for r in rand]
            luck = {k: round(lib.percentile(m[k], [x[k] for x in rm]), 3) for k in ("sharpe", "at20")}
            name = f"tilt on {trait}^{p}, {pool_name}"
            res[name] = {"tilt": m, "equal": m0, "luck_shuffled_weights": luck,
                         "shuffled_median": {k: round(float(np.median([x[k] for x in rm])), 4) for k in ("sharpe", "at20")}}
            print(f"{name:38s} tilt {m['sharpe']:.2f} / {m['at20']:.3f}  equal {m0['sharpe']:.2f} / {m0['at20']:.3f}  "
                  f"shuffled {res[name]['shuffled_median']['sharpe']:.2f} / {res[name]['shuffled_median']['at20']:.3f}  luck {luck['sharpe']:.3f} / {luck['at20']:.3f}", flush=True)
(lib.HERE / "iter11_tilt.json").write_text(json.dumps(res, indent=1, default=str))

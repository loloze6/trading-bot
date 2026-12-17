"""Iteration 5: how many coins? What one more coin is worth at a 20 % fall.

Random lists of k coins, drawn at every window start from 2022 among the eligible coins (the tested coins; and the whole
pool of 28), held 4 months, chained to 2026-08; 300 draws per k. Per k: the median and the 10th-90th percentiles of
the Sharpe, the worst fall (unscaled, at the coin factors) and the yearly return at a 20 % fall. The slope at the
present list's size is the diversification a removed coin costs.

Coins read: the pool (28). Years: judged 2022-01 to 2026-08.
Why this cannot leak: random lists, coin factors from the days before each review (lib.coin_factors).
"""
import json
import numpy as np
import cslib as lib
import rules

N, G, A = rules.N, rules.G, rules.A
rng = np.random.default_rng(5)
REV = [(d0, d1, list(rules.traits(d0).index), lib.coin_factors(G, A, d0)) for d0, d1 in rules.reviews()]
res = {}
for pool_name, pool in (("tested", lib.POOL_TESTED), ("pool 28", lib.POOL)):
    for k in (3, 5, 7, 9, 11, 13, 15, 17, 19, 22, 25, 28):
        if k > len(pool):
            continue
        ms = []
        for _ in range(300 if k < len(pool) else 1):
            parts = []
            for d0, d1, have, cf in REV:
                elig = [c for c in pool if c in have]
                parts.append(lib.portfolio(N, list(rng.choice(elig, min(k, len(elig)), replace=False)), cf, d0, d1))
            ms.append(lib.measures(lib.chain(parts)))
        q = lambda key, p: round(float(np.nanpercentile([m[key] for m in ms], p)), 4)
        res[f"{pool_name}, k={k}"] = {key: [q(key, 10), q(key, 50), q(key, 90)] for key in ("sharpe", "worst_fall", "at20", "yearly")}
        print(pool_name, k, res[f"{pool_name}, k={k}"], flush=True)
(lib.HERE / "iter5_how_many.json").write_text(json.dumps(res, indent=1))

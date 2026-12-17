"""Iteration 19: the most traded coins, as a cut reviewed over time and as a fixed list, across the band.

(1) Reviewed at every window start (from 2022) or every 1 January: keep the share s of the eligible coins with the
    highest median daily traded value on Kraken over the 365 days before (CFX, AXS: Binance volume, left out of the
    ranking and of the pool here); s = 1/3, 1/2, 2/3; pools: the tested coins, the pool of 28 (minus CFX, AXS).
(2) Fixed at 2022-01-01 (iteration 18's design): the same shares.
Against the present choice (tested coins eligible), all eligible, random lists of the cut's size.

Coins read: the pool (28; CFX, AXS left out of this rule). Judged 2022-01 to 2026-08.
Why this cannot leak: volumes and coin factors before each review; judged after.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import rules

POOL26 = [c for c in lib.POOL if c not in ("CFX", "AXS")]
res = {}
for every in ("window", "year"):
    for pool_name, pool in (("tested", lib.POOL_TESTED), ("pool 26", POOL26)):
        for share in (1 / 3, 1 / 2, 2 / 3):
            s, r, p = rules.run(lambda tr, el, share=share: rules.pick(tr, el, "volume", share), every=every, pool=pool, draws=300)
            m = rules.report(s, r)
            name = f"most traded {share:.2f}, {every} review, {pool_name}"
            res[name] = {"m": m, "picks": p}
            print(f"{name:42s} rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f}  tested {m['tested']['sharpe']:.2f} / {m['tested']['at20']:.3f}  "
                  f"all {m['all']['sharpe']:.2f} / {m['all']['at20']:.3f}  random {m['random, median']['sharpe']:.2f} / {m['random, median']['at20']:.3f}  "
                  f"luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}  windows {m['windows_rule_above_tested']}", flush=True)
# (2) fixed at 2022-01-01
N, G, A = rules.N, rules.G, rules.A
d0, d1 = pd.Timestamp("2022-01-01"), pd.Timestamp("2026-09-01")
tr = rules.traits(d0)
cf = lib.coin_factors(G, A, d0)
rng = np.random.default_rng(19)
for pool_name, pool in (("tested", lib.POOL_TESTED), ("pool 26", POOL26)):
    el = [c for c in pool if c in tr.index]
    for share in (1 / 3, 1 / 2, 2 / 3):
        pick = rules.pick(tr.loc[el], el, "volume", share)
        m = lib.measures(lib.portfolio(N, pick, cf, d0, d1))
        rand = [lib.measures(lib.portfolio(N, list(rng.choice(el, len(pick), replace=False)), cf, d0, d1)) for _ in range(2000)]
        luck = {q: round(lib.percentile(m[q], [x[q] for x in rand]), 3) for q in ("sharpe", "at20")}
        allm = lib.measures(lib.portfolio(N, el, cf, d0, d1))
        name = f"fixed 2022-01: most traded {share:.2f}, {pool_name}"
        res[name] = {"m": m, "all": allm, "luck": luck, "coins": pick}
        print(f"{name:42s} rule {m['sharpe']:.2f} / {m['at20']:.3f}  all {allm['sharpe']:.2f} / {allm['at20']:.3f}  luck {luck['sharpe']:.3f} / {luck['at20']:.3f}  {pick}")
(lib.HERE / "iter19_volume_cut.json").write_text(json.dumps(res, indent=1, default=str))

"""Iteration 6: light screens (a coin enters or stays unless it fails a test), not cuts.

Each screen is one rule for every coin, applied at every window start from 2022 to the eligible pool coins, with a
threshold relative to the present choice at that date (so no number is fitted): a coin is traded unless its trait is
worse than the present choice's (the tested coins eligible then) lower quartile (the band: the 10th, 25th and 40th
percentiles).
  S1 follow  : correlation with the market, 365 days, below the tested coins' percentile -> out
  S2 costS   : cost in Sharpe units on v8's record, 365 days, above the tested coins' (100 - p)th percentile -> out
  S3 volume  : Kraken median traded value, 365 days, below the percentile -> out (found on the judge part: shown only)
  S4 follow and costS together
Applied (i) to the whole pool of 28 (entry and exit), (ii) as an entry screen only: the tested coins always kept, new
coins admitted when they pass. References: the present choice; the tested coins plus every new coin; random lists of
the rule's size from the pool.

Coins read: the pool (28). Years: judged 2022-01 to 2026-08.
Why this cannot leak: thresholds and traits from the 365 days before each review; judged after (rules.py).
"""
import json
import numpy as np
import cslib as lib
import rules

res = {}


def screen(keys, pct, entry_only):
    def select(tr, elig):
        ref = tr.loc[[c for c in elig if c in lib.POOL_TESTED]]
        ok = np.ones(len(tr), bool)
        for k in keys:
            if k == "costS":
                ok &= ~(tr[k] > np.nanpercentile(ref[k], 100 - pct)).to_numpy()
            else:
                ok &= ~(tr[k] < np.nanpercentile(ref[k], pct)).to_numpy()
        keep = [c for c, o in zip(tr.index, ok) if o or (entry_only and c in lib.POOL_TESTED)]
        return keep
    return select


for keys in (["follow"], ["costS"], ["volume"], ["follow", "costS"]):
    for entry_only in (False, True):
        for pct in (10, 25, 40):
            name = f"{'+'.join(keys)} p{pct} {'entry only (tested kept)' if entry_only else 'entry and exit'}"
            s, r, p = rules.run(screen(keys, pct, entry_only), pool=lib.POOL, draws=300)
            m = rules.report(s, r)
            res[name] = {"from 2022": m, "picks": p}
            n = np.mean([len(v) for v in p.values()])
            print(f"{name:46s} coins {n:4.1f}  rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f}  tested {m['tested']['sharpe']:.2f} / "
                  f"{m['tested']['at20']:.3f}  all {m['all']['sharpe']:.2f} / {m['all']['at20']:.3f}  random {m['random, median']['sharpe']:.2f} / "
                  f"{m['random, median']['at20']:.3f}  luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}  windows {m['windows_rule_above_tested']}", flush=True)
(lib.HERE / "iter6_screens.json").write_text(json.dumps(res, indent=1, default=str))

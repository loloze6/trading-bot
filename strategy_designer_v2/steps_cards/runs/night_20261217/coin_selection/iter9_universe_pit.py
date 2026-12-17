"""Iteration 9: the research universe's rule (common/coins.md) applied point in time, against the present choice.

At every window start d0 from 2022, a pool coin is in when, on the data before d0:
  (1) liquid: the median daily traded value of its Kraken market over the 365 days before d0 is at least L USD
      (coins.md: 100,000; band 50,000, 100,000, 200,000). CFX and AXS have no Kraken history before 2026 and 2021-07
      in our files (their files are Binance's): they are left out of this rule (flagged); APT's file is the venue's
      futures (its traded value counted, flagged);
  (2) old enough: at least Y years since its first traded day (coins.md: 3; band 2, 3, 4).
The present choice (the 19 tested coins) was drawn on 2026-11-26 with that rule on the 12 months before that date:
the difference between the two is the hindsight in the present choice's 2022-2026 figure.

Coins read: the pool (28). Years: judged 2022-01 to 2026-08.
Why this cannot leak: the liquidity and age of a coin at d0 use its daily bars before d0 only; judged after.
"""
import json
import numpy as np
import cslib as lib
import rules
import iter2_traits as it

V = it.V
NO_KRAKEN = {"CFX", "AXS"}
first = it.first


def universe(L, Y):
    def select(tr, elig):
        out = []
        for c in elig:
            if c in NO_KRAKEN:
                continue
            d0 = tr.attrs["d0"]
            v = V[c][(V.index >= d0 - np.timedelta64(365, "D")) & (V.index < d0)].dropna()
            if len(v) >= 300 and v.median() >= L and (d0 - first[c]).days >= 365 * Y:
                out.append(c)
        return out
    return select


_traits = rules.traits


def traits_with_date(d0):
    tr = _traits(d0)
    tr.attrs["d0"] = d0
    return tr


rules.traits = traits_with_date
res = {}
for L in (50_000, 100_000, 200_000):
    for Y in (2, 3, 4):
        name = f"universe point in time: {L:,} USD a day, {Y} years"
        s, r, p = rules.run(universe(L, Y), pool=lib.POOL, draws=300)
        m = rules.report(s, r)
        res[name] = {"from 2022": m, "picks": p}
        n = np.mean([len(v) for v in p.values()])
        tested_in = np.mean([len([c for c in v if c in lib.POOL_TESTED]) for v in p.values()])
        new_in = np.mean([len([c for c in v if c in lib.NEW]) for v in p.values()])
        print(f"{name:52s} coins {n:4.1f} (tested {tested_in:4.1f}, new {new_in:3.1f})  rule {m['rule']['sharpe']:.2f} / {m['rule']['at20']:.3f}  "
              f"tested {m['tested']['sharpe']:.2f} / {m['tested']['at20']:.3f}  all {m['all']['sharpe']:.2f} / {m['all']['at20']:.3f}  "
              f"random {m['random, median']['sharpe']:.2f} / {m['random, median']['at20']:.3f}  luck {m['luck']['sharpe']:.3f} / {m['luck']['at20']:.3f}", flush=True)
(lib.HERE / "iter9_universe_pit.json").write_text(json.dumps(res, indent=1, default=str))
for d, v in res["universe point in time: 100,000 USD a day, 3 years"]["picks"].items():
    print(d, len(v), "out of the tested:", [c for c in lib.POOL_TESTED if c not in v], "new in:", [c for c in v if c in lib.NEW])

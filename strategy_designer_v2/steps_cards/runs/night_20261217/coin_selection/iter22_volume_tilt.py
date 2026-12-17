"""Iteration 22: lean on the most traded coins without dropping any (a tilt), against the cut of iteration 20.

At every window start from 2022, each eligible coin's weight = (its rank by Kraken traded value, 1 = least traded)^p,
averaging 1 over the list; p = 1, 2, 3 (a gentle to a steep lean). Also weight proportional to the traded value itself
(the index way: by size), and its square root. Every coin of the list kept: the diversification stays.
Lists: the present choice's coins (tested), the pool of 26 (CFX, AXS out: Binance volume). After measured costs; and
after funding for the tested coins (stage 1's file). Luck: the same weights shuffled among the coins (300 draws).

Coins read: the pool (26). Judged 2022-01 to 2026-08.
Why this cannot leak: weights and coin factors from the 365 days before each review; judged after.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import rules
import iter2_traits as it

N0, G, A = rules.N, rules.G, rules.A
f = pd.read_csv(lib.HERE.parents[4] / "live_preparation/funding/out/coin_days.csv.gz", usecols=["day", "coin", "cost"], parse_dates=["day"])
f["coin"] = f.coin.str[:-3]
F = f.pivot_table(index="day", columns="coin", values="cost").reindex(index=N0.index, columns=N0.columns).fillna(0.0)
POOL26 = [c for c in lib.POOL if c not in ("CFX", "AXS")]
REV = [(d0, d1, rules.traits(d0), lib.coin_factors(G, A, d0)) for d0, d1 in rules.reviews()]
rng = np.random.default_rng(22)
V = {}


def tilted(N, coins, w, cf, d0, d1):
    x = N[(N.index >= d0) & (N.index < d1)][coins] * pd.Series({c: cf[c] * w[c] for c in coins})
    return x.mean(axis=1, skipna=True).dropna()


def weights(tr, el, how):
    v = tr.loc[el, "volume"]
    if how.startswith("rank^"):
        w = v.rank() ** float(how[5:])
    elif how == "value":
        w = np.exp(v)
    elif how == "sqrt value":
        w = np.exp(v / 2)
    else:
        w = pd.Series(1.0, index=el)
    return w / w.mean()


res = {}
for costs, N in (("after measured costs", N0), ("after costs and funding", N0 - F)):
    for pool_name, pool in (("tested", lib.POOL_TESTED), ("pool 26", POOL26)):
        if costs.endswith("funding") and pool_name != "tested":
            continue
        for how in ("equal", "rank^1", "rank^2", "rank^3", "sqrt value", "value"):
            parts, rand = [], [[] for _ in range(300)]
            for d0, d1, tr, cf in REV:
                el = [c for c in pool if c in tr.index and not np.isnan(tr.loc[c, "volume"])]
                w = weights(tr, el, how)
                parts.append(tilted(N, el, w, cf, d0, d1))
                if how != "equal":
                    for i in range(300):
                        rand[i].append(tilted(N, el, pd.Series(rng.permutation(w.values), index=el), cf, d0, d1))
            m = lib.measures(lib.chain(parts))
            row = {"m": m}
            if how != "equal":
                rm = [lib.measures(lib.chain(r)) for r in rand]
                row["luck"] = {k: round(lib.percentile(m[k], [x[k] for x in rm]), 3) for k in ("sharpe", "at20")}
                row["shuffled_median"] = {k: round(float(np.median([x[k] for x in rm])), 4) for k in ("sharpe", "at20")}
                # how concentrated: the largest coin's share of the weight at the last review
                row["largest_weight_share_last"] = round(float(w.max() / w.sum()), 3)
            name = f"{how}, {pool_name}, {costs}"
            res[name] = row
            print(f"{name:52s} {m['sharpe']:.2f} / {m['at20']:.3f} (fall {m['worst_fall']:.3f})  "
                  + (f"luck {row['luck']['sharpe']:.3f} / {row['luck']['at20']:.3f}  top weight {row['largest_weight_share_last']}" if how != "equal" else ""), flush=True)
(lib.HERE / "iter22_volume_tilt.json").write_text(json.dumps(res, indent=1, default=str))

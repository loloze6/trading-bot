"""Iteration 23: the lean toward the most traded coins in the judge's frame (common/change.md): each portfolio sized from
its own worst fall over all years (size = 0.40 / (2 x worst fall), i.e. scaled to a 20 % fall over all years), its
yearly return at that size read on all years and on the judge part (from 2022). A change helps when it is higher on
both, at every setting of its band.

Reviews at every window start from 2018 (the first date with 365 days of record on at least 3 tested coins); the
tested coins (the funding file covers them) and the pool of 26; after measured costs, and after funding for the
tested coins. Weights as iteration 22; the top-N cut as iteration 20.
Coins read: the pool (26). Years: 2018-01 to 2026-08 (all), 2022-01 to 2026-08 (the judge part).
Why this cannot leak: weights, cuts and coin factors from the days before each review; the size is a reading the same
for every portfolio (each from its own fall).
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import rules

N0, G, A = rules.N, rules.G, rules.A
f = pd.read_csv(lib.HERE.parents[4] / "live_preparation/funding/out/coin_days.csv.gz", usecols=["day", "coin", "cost"], parse_dates=["day"])
f["coin"] = f.coin.str[:-3]
F = f.pivot_table(index="day", columns="coin", values="cost").reindex(index=N0.index, columns=N0.columns).fillna(0.0)
POOL26 = [c for c in lib.POOL if c not in ("CFX", "AXS")]
REV = [(d0, d1, rules.traits(d0), lib.coin_factors(G, A, d0)) for d0, d1 in rules.reviews(start="2018-01-01")]


def series(N, pool, how):
    parts = []
    for d0, d1, tr, cf in REV:
        el = [c for c in pool if c in tr.index and not np.isnan(tr.loc[c, "volume"])]
        if not el:
            continue
        v = tr.loc[el, "volume"]
        if how.startswith("top "):
            el = list(v.sort_values(ascending=False).index[:int(how[4:])])
            w = pd.Series(1.0, index=el)
        elif how.startswith("rank^"):
            w = v.rank() ** float(how[5:])
        elif how == "sqrt value":
            w = np.exp(v / 2)
        elif how == "value":
            w = np.exp(v)
        else:
            w = pd.Series(1.0, index=el)
        w = w / w.mean()
        x = N[(N.index >= d0) & (N.index < d1)][el] * pd.Series({c: cf[c] * w[c] for c in el})
        parts.append(x.mean(axis=1, skipna=True).dropna())
    return lib.chain(parts)


def judge(r):
    eq = (1 + r).cumprod()
    wf = float((1 - eq / eq.cummax()).max())
    k = 0.20 / wf
    out = {"worst_fall_all_years": round(wf, 4), "scale": round(k, 3)}
    for name, s in (("all years", r), ("from 2022", r[r.index >= "2022-01-01"]), ("2018-2021", r[r.index < "2022-01-01"])):
        e = (1 + k * s).cumprod()
        out[name] = round(float(e.iloc[-1] ** (365 / len(s)) - 1), 4)
        out[name + " sharpe"] = round(float(s.mean() / s.std() * np.sqrt(365)), 3)
    return out


res = {}
for costs, N, pools in (("after measured costs", N0, (("tested", lib.POOL_TESTED), ("pool 26", POOL26))),
                        ("after costs and funding", N0 - F, (("tested", lib.POOL_TESTED),))):
    for pool_name, pool in pools:
        for how in ("equal", "rank^1", "rank^2", "rank^3", "sqrt value", "value", "top 3", "top 5", "top 8"):
            j = judge(series(N, pool, how))
            res[f"{how}, {pool_name}, {costs}"] = j
            print(f"{how:10s} {pool_name:8s} {costs:24s} all years {j['all years']:.3f} (Sh {j['all years sharpe']:.2f})  from 2022 {j['from 2022']:.3f} (Sh {j['from 2022 sharpe']:.2f})  "
                  f"2018-21 {j['2018-2021']:.3f} (Sh {j['2018-2021 sharpe']:.2f})  fall {j['worst_fall_all_years']:.3f}", flush=True)
(lib.HERE / "iter23_judge_frame.json").write_text(json.dumps(res, indent=1))

"""The rule machinery for the night's coin-selection tests: a list reviewed at fixed dates, judged after each.

A rule = (pool, trait, direction, share kept). At each review date d0, the pool's coins with at least 365 days of
daily bars and of record before d0 are eligible; each gets its trait (iter2_traits.traits_at: 365 days before d0);
the share kept, best first, is held until the next review. The references at each date: the present choice (the
tested pool coins eligible then), all eligible coins, and random lists of the same size from the same eligible coins.

Why this cannot leak: the list is fixed at d0 from data before d0 (traits, coin factors); it is judged on the days from
d0 to the next review; the scale to a 20 % fall is measured on the judged days, the same for every list.
"""
import json
import numpy as np
import pandas as pd
import cslib as lib
import iter2_traits as it

T = it.T
N, G, A = T["net"], T["gross"], T["active"]
WINDOWS = [pd.Timestamp(w["test"]["start"]) for w in json.loads(
    (lib.HERE.parents[2] / "04_backtest/windows/research_2016.json").read_text())] + [pd.Timestamp("2026-09-01")]
_cache = {}


def traits(d0):
    if d0 not in _cache:
        _cache[d0] = it.traits_at(d0)
    return _cache[d0]


def reviews(start="2022-01-01", every="window"):
    if every == "window":
        ds = [d for d in WINDOWS if d >= pd.Timestamp(start)]
    else:
        ds = [pd.Timestamp(f"{y}-01-01") for y in range(pd.Timestamp(start).year, 2027)] + [pd.Timestamp("2026-09-01")]
    return list(zip(ds[:-1], ds[1:]))


def pick(tr, pool, key, share, higher=True):
    tr = tr[tr.index.isin(pool)]
    s = tr[key] if callable(key) is False else key(tr)
    s = s.dropna()
    order = s.sort_values(ascending=not higher).index.tolist()
    k = max(1, int(round(share * len(order))))
    return order[:k]


def run(select, start="2022-01-01", every="window", pool=lib.POOL, draws=500, seed=1):
    """select(tr, eligible) -> list of coins. Returns the chained daily returns of the rule, the present choice, all
    eligible coins, and `draws` random lists of the rule's size; and the picks per date."""
    rng = np.random.default_rng(seed)
    out = {"rule": [], "tested": [], "all": []}
    rand = [[] for _ in range(draws)]
    picks = {}
    for d0, d1 in reviews(start, every):
        tr = traits(d0)
        elig = [c for c in pool if c in tr.index]
        chosen = select(tr.loc[elig], elig)
        cf = lib.coin_factors(G, A, d0)
        picks[str(d0.date())] = chosen
        out["rule"].append(lib.portfolio(N, chosen, cf, d0, d1))
        out["tested"].append(lib.portfolio(N, [c for c in elig if c in lib.POOL_TESTED], cf, d0, d1))
        out["all"].append(lib.portfolio(N, elig, cf, d0, d1))
        for i in range(draws):
            rand[i].append(lib.portfolio(N, list(rng.choice(elig, len(chosen), replace=False)), cf, d0, d1))
    series = {k: lib.chain(v) for k, v in out.items()}
    return series, [lib.chain(v) for v in rand], picks


def report(series, rand, frm=None, to=None):
    cut = lambda v: v[(v.index >= (frm or v.index.min())) & (v.index < (to or v.index.max() + pd.Timedelta("1D")))]
    s = {k: cut(v) for k, v in series.items()}
    rr = [cut(r) for r in rand]
    m = {k: lib.measures(v) for k, v in s.items()}
    rm = [lib.measures(r) for r in rr]
    m["random, median"] = {k: round(float(np.nanmedian([x[k] for x in rm])), 4) for k in ("sharpe", "at20")}
    m["luck"] = {k: round(lib.percentile(m["rule"][k], [x[k] for x in rm]), 3) for k in ("sharpe", "at20")}
    # windows where the rule beats the present choice (mean daily return, both at their coin factors)
    w = T["window"]
    d = pd.DataFrame({"rule": s["rule"], "tested": s["tested"]}).dropna()
    d["w"] = w.reindex(d.index).values
    g = d.groupby("w").mean()
    m["windows_rule_above_tested"] = f"{int((g.rule > g.tested).sum())} of {len(g)}"
    yr = d.groupby(d.index.year).apply(lambda x: pd.Series({"rule": lib.measures(x.rule)["sharpe"],
                                                            "tested": lib.measures(x.tested)["sharpe"]}))
    m["per_year_sharpe"] = yr.round(2).to_dict(orient="index")
    return m

"""Iteration 1: does a coin's result for the portfolio persist from one period to the next?

(1) Per coin and calendar year: the Sharpe of v8's net return on the coin (scale-free, so no coin factor needed).
    Rank correlation (Spearman) between consecutive years across the coins present in both; the mean over the year
    pairs; luck: the coins' labels shuffled within each year (2,000 times).
(2) The halves: per coin, the Sharpe on windows 1-18 (2016-2021) against windows 19-32 (2022-2026-08), coins with at
    least 365 days in each half.
(3) A rule by past result, judged on the year after: every 1 January from 2019, the pool's coins with at least 365 days
    of record before that date are ranked by their Sharpe after costs on all days before it; the top half is held for
    the year. Compared with all those coins, the bottom half, and 1,000 random lists of the same size from the same
    coins at each date.

Coins read: the pool (19 tested coins that are not final coins, 9 coin-choice replay coins); ZEC and XMR in (1) and (2)
only, as data. Years: 2016-01 to 2026-08.
Why this cannot leak: in (3) each list is fixed on 1 January from the days before it, and judged on the days after;
coin factors are measured before the date (lib.coin_factors). (1) and (2) are descriptions, choosing nothing.
"""
import json
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
import cslib as lib

T = lib.load()
N, G, A = T["net"], T["gross"], T["active"]
rng = np.random.default_rng(20261217)


def sharpe(x):
    x = x.dropna()
    return x.mean() / x.std() * np.sqrt(365) if len(x) >= 120 and x.std() > 0 else np.nan


out = {}
coins = lib.POOL + lib.DATA_ONLY
years = sorted(set(N.index.year))
Y = pd.DataFrame({y: {c: sharpe(N.loc[N.index.year == y, c]) for c in coins} for y in years})
out["per_year_sharpe"] = Y.round(2).to_dict()


def mean_rho(Y):
    rs = []
    for a, b in zip(Y.columns[:-1], Y.columns[1:]):
        m = Y[[a, b]].dropna()
        if len(m) >= 6:
            rs.append(spearmanr(m[a], m[b])[0])
    return float(np.mean(rs)), len(rs)


rho, pairs = mean_rho(Y)
null = []
for _ in range(2000):
    Z = Y.copy()
    for y in Z.columns:
        v = Z[y].dropna()
        Z.loc[v.index, y] = rng.permutation(v.values)
    null.append(mean_rho(Z)[0])
out["year_to_year"] = {"mean_spearman": round(rho, 3), "pairs": pairs,
                       "luck_p_one_sided": round(float((np.array(null) >= rho).mean()), 3),
                       "per_pair": {f"{a}->{b}": round(spearmanr(*Y[[a, b]].dropna().T.values)[0], 3)
                                    for a, b in zip(Y.columns[:-1], Y.columns[1:]) if len(Y[[a, b]].dropna()) >= 6}}

split = pd.Timestamp("2022-01-01")
h1 = {c: sharpe(N.loc[N.index < split, c]) for c in coins}
h2 = {c: sharpe(N.loc[N.index >= split, c]) for c in coins}
H = pd.DataFrame({"h1": h1, "h2": h2}).dropna()
out["halves"] = {"coins": len(H), "spearman": round(float(spearmanr(H.h1, H.h2)[0]), 3),
                 "p": round(float(spearmanr(H.h1, H.h2)[1]), 3), "table": H.round(2).sort_values("h1").to_dict()}

# (3) the rule by past result, yearly review
pieces = {"top half": [], "bottom half": [], "all": []}
rand = {i: [] for i in range(1000)}
picks = {}
for y in range(2019, 2027):
    d0, d1 = pd.Timestamp(f"{y}-01-01"), pd.Timestamp(f"{y + 1}-01-01")
    past = N[N.index < d0]
    elig = [c for c in lib.POOL if past[c].notna().sum() >= 365]
    if len(elig) < 4:
        continue
    cf = lib.coin_factors(G, A, d0)
    score = {c: sharpe(past[c]) for c in elig}
    order = sorted(elig, key=lambda c: -score[c])
    k = len(order) // 2
    picks[y] = {"top": order[:k], "bottom": order[-k:], "eligible": len(elig)}
    pieces["top half"].append(lib.portfolio(N, order[:k], cf, d0, d1))
    pieces["bottom half"].append(lib.portfolio(N, order[-k:], cf, d0, d1))
    pieces["all"].append(lib.portfolio(N, elig, cf, d0, d1))
    for i in range(1000):
        rand[i].append(lib.portfolio(N, list(rng.choice(elig, k, replace=False)), cf, d0, d1))
res = {}
for name, frm in (("2019-2026", "2019-01-01"), ("2022-2026 (judge part)", "2022-01-01")):
    r = {n: lib.chain(p) for n, p in pieces.items()}
    r = {n: s[s.index >= frm] for n, s in r.items()}
    m = {n: lib.measures(s) for n, s in r.items()}
    rm = [lib.measures(lib.chain(p).loc[frm:]) for p in rand.values()]
    m["random half, median"] = {k: round(float(np.nanmedian([x[k] for x in rm])), 4) for k in ("sharpe", "at20")}
    m["luck: share of random lists at or above the top half"] = {
        k: round(lib.percentile(m["top half"][k], [x[k] for x in rm]), 3) for k in ("sharpe", "at20")}
    res[name] = m
out["rule_past_result"] = {"picks": picks, "results": res}
(lib.HERE / "iter1_persistence.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps({k: out[k] for k in ("year_to_year",)}, indent=1))
print(json.dumps({k: v for k, v in out["halves"].items() if k != "table"}, indent=1))
print(pd.DataFrame(out["halves"]["table"]).T.to_string())
print(json.dumps(res, indent=1))

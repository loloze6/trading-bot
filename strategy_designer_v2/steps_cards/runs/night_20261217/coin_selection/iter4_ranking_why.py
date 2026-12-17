"""Iteration 4: why the ranking (topic 69) chose coins v8 earns less on, in the terms of its own assumptions (topic 71).

(a) Its diversification term uses the coins' PRICE correlations; the portfolio adds v8's RETURNS on each coin. For every
    pair of pool coins with at least 365 common days from 2022: the price-return correlation against the correlation of
    v8's net returns on the two coins. How much of the price diversification reaches the portfolio?
(b) Its assumption 1, every coin earns the same Sharpe before costs: per coin, v8's Sharpe before costs from 2022 (the
    years every pool coin but the youngest covers) against the coin's mean correlation with the market over the same
    days; and the ranking's rank against the same correlation.
(c) Its cost term: the spread of the cost in Sharpe units across the ranked coins against the spread of v8's Sharpe
    across the coins.

Coins read: the pool (28). The ranking's ranks and costs are read from runs/coin_choice_replay/ranking.csv (its pool
coins only). Years: 2022-01 to 2026-08.
Why this cannot leak: a description of finished records and of a ranking already made; it chooses nothing.
"""
import json
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, pearsonr
import cslib as lib
import iter2_traits as it

N, Gr = it.T["net"], it.T["gross"]
R, M = it.R, it.M
frm = pd.Timestamp("2022-01-01")
pool = lib.POOL
rank = pd.read_csv(lib.HERE.parent.parent / "coin_choice_replay/ranking.csv").set_index("coin")

# (a) pairs
rows = []
Rp, Np = R[R.index >= frm], N[N.index >= frm]
for i, a in enumerate(pool):
    for b in pool[i + 1:]:
        both = Np[[a, b]].dropna().index.intersection(Rp[[a, b]].dropna().index)
        if len(both) < 365:
            continue
        rows.append({"a": a, "b": b, "price_corr": Rp.loc[both, a].corr(Rp.loc[both, b]),
                     "v8_corr": Np.loc[both, a].corr(Np.loc[both, b]), "days": len(both)})
P = pd.DataFrame(rows)
slope = np.polyfit(P.price_corr, P.v8_corr, 1)
a_out = {"pairs": len(P), "mean_price_corr": round(P.price_corr.mean(), 3), "mean_v8_corr": round(P.v8_corr.mean(), 3),
         "pearson": round(pearsonr(P.price_corr, P.v8_corr)[0], 3), "slope": round(slope[0], 3), "intercept": round(slope[1], 3)}

# (b) per coin
per = {}
for c in pool:
    g = Gr[c][Gr.index >= frm].dropna()
    x = R[c][R.index >= frm].dropna()
    per[c] = {"sharpe_before_costs_from_2022": g.mean() / g.std() * np.sqrt(365),
              "sharpe_after_costs_from_2022": N[c][N.index >= frm].dropna().pipe(lambda s: s.mean() / s.std() * np.sqrt(365)),
              "follow_from_2022": x.corr(M.reindex(x.index)), "vol_from_2022": x.std() * np.sqrt(365),
              "days": len(g), "tested": c in lib.POOL_TESTED,
              "ranking_rank": rank["rank"].get(c, np.nan), "ranking_cost_sharpe_units": rank["cost"].get(c, np.nan)}
C = pd.DataFrame(per).T.astype({"tested": bool})
for k in ["sharpe_before_costs_from_2022", "sharpe_after_costs_from_2022", "follow_from_2022", "vol_from_2022",
          "ranking_rank", "ranking_cost_sharpe_units", "days"]:
    C[k] = C[k].astype(float)
b_out = {
    "spearman_sharpe_before_vs_follow": [round(v, 3) for v in spearmanr(C.sharpe_before_costs_from_2022, C.follow_from_2022)],
    "spearman_sharpe_before_vs_vol": [round(v, 3) for v in spearmanr(C.sharpe_before_costs_from_2022, C.vol_from_2022)],
    "spearman_rank_vs_follow": [round(v, 3) for v in spearmanr(C.ranking_rank, C.follow_from_2022, nan_policy="omit")],
    "follow_mean_tested": round(C[C.tested].follow_from_2022.mean(), 3),
    "follow_mean_new": round(C[~C.tested].follow_from_2022.mean(), 3),
    "sharpe_before_mean_tested": round(C[C.tested].sharpe_before_costs_from_2022.mean(), 3),
    "sharpe_before_mean_new": round(C[~C.tested].sharpe_before_costs_from_2022.mean(), 3)}
# within the tested and within the new coins
for grp, m in (("tested", C.tested), ("new", ~C.tested)):
    b_out[f"spearman_sharpe_before_vs_follow_{grp}"] = [round(v, 3) for v in spearmanr(C[m].sharpe_before_costs_from_2022, C[m].follow_from_2022)]
# (c)
c_out = {"cost_sharpe_units_range": [round(C.ranking_cost_sharpe_units.min(), 3), round(C.ranking_cost_sharpe_units.max(), 3)],
         "cost_sharpe_units_sd": round(C.ranking_cost_sharpe_units.std(), 3),
         "v8_sharpe_before_costs_sd": round(C.sharpe_before_costs_from_2022.std(), 3),
         "measured_cost_drag_sd": round((C.sharpe_before_costs_from_2022 - C.sharpe_after_costs_from_2022).std(), 3),
         "measured_cost_drag_mean": round((C.sharpe_before_costs_from_2022 - C.sharpe_after_costs_from_2022).mean(), 3)}
out = {"a_pairs": a_out, "b_per_coin": b_out, "c_cost": c_out,
       "table": C.sort_values("ranking_rank").round(3).to_dict(orient="index")}
(lib.HERE / "iter4_ranking_why.json").write_text(json.dumps(out, indent=1, default=str))
print(json.dumps({k: v for k, v in out.items() if k != "table"}, indent=1))
print(C.sort_values("ranking_rank").round(2).to_string())

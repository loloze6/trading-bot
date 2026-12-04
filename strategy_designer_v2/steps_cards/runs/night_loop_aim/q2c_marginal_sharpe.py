"""Q2 (c'), the textbook condition at the candidate level: adding a strategy raises the portfolio's Sharpe when its own
Sharpe is above its correlation with the portfolio times the portfolio's Sharpe. Read on the first half (windows 1-18)
for each leave-one-in candidate; judged by its gain on the second half (windows 19-32). Also on the whole period
(in sample). Read only. Writes q2c_marginal_sharpe.json and adds the columns to q2c_candidates.csv."""
import json
import numpy as np
from common_read import *

w9 = weights_of("v9"); d9 = daily(w9)
wd = wday_from(w9); split = wd[wd >= 19].index.min()
L = pd.read_csv(OUT / "q2_leave_one_in.csv")
rows = []
for k in L.key:
    a = cr(k).ret.groupby(level="day").mean().dropna()
    for half, m in (("h1", lambda x: x[x.index < split]), ("all", lambda x: x)):
        j = pd.concat([m(a), m(d9)], axis=1, join="inner").dropna()
        sa = j.iloc[:, 0].mean() / j.iloc[:, 0].std() * np.sqrt(365) if len(j) > 30 else np.nan
        sp = m(d9).mean() / m(d9).std() * np.sqrt(365)
        rho = j.corr().iloc[0, 1] if len(j) > 30 else np.nan
        rows.append({"key": k, "half": half, "sharpe": sa, "corr": rho, "port_sharpe": sp, "margin": sa - rho * sp})
M = pd.DataFrame(rows).pivot(index="key", columns="half", values=["sharpe", "corr", "margin"])
M.columns = [f"{a}_{b}" for a, b in M.columns]
L = L.merge(M, left_on="key", right_index=True)
L.to_csv(OUT / "q2c_candidates.csv", index=False)
res = {}
for cond, gain in (("margin_h1", "gain_sharpe_h2"), ("margin_h1", "gain_yearly20_h2"), ("margin_all", "gain_sharpe"), ("margin_all", "gain_yearly20")):
    ok = L[cond].notna()
    pas = L[ok & (L[cond] > 0)]; fail = L[ok & (L[cond] <= 0)]
    res[f"{cond} -> {gain}"] = {"pass": len(pas), "pass_gain_pos": int((pas[gain] > 0).sum()), "pass_mean_gain": round(float(pas[gain].mean()), 4),
                                "fail": len(fail), "fail_gain_pos": int((fail[gain] > 0).sum()), "fail_mean_gain": round(float(fail[gain].mean()), 4),
                                "spearman": round(float(L.loc[ok, [cond, gain]].rank().corr().iloc[0, 1]), 3)}
# by main box: does the condition pass more in boxes with money left?
res["pass_by_main_box"] = L.groupby("main_box").apply(lambda g: f"{int((g.margin_all > 0).sum())} of {len(g)}", include_groups=False).to_dict()
json.dump(res, open(OUT / "q2c_marginal_sharpe.json", "w"), indent=1)
print(json.dumps(res, indent=1))

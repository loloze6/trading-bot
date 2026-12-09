def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = 14
    rows = []
    for coin, wins in data["bars"].items():
        # drift: mean 14-bar return on grid over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allr.append(c[i + H] / c[i] - 1)
        drift = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            c = b["close"].values
            f = b["forecast"].values
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            for i in range(0, len(c) - H, H):
                r = c[i + H] / c[i] - 1
                r7 = c[i + 7] / c[i] - 1 if i + 7 < len(c) else np.nan
                r28 = c[i] / c[i - 28] - 1 if i >= 28 else np.nan
                er = np.nan
                if i >= 28:
                    seg = c[i - 28:i + 1]
                    er = abs(seg[-1] - seg[0]) / np.sum(np.abs(np.diff(seg)))
                rows.append(dict(coin=coin, w=w, i=i, f=f[i], r=r, r7=r7, drift=drift,
                                 r28=r28, er=er, tr=tr[i], ag=ag[i],
                                 day=b["timestamp"].iloc[i]))
    d = pd.DataFrame(rows)
    d["ex_short"] = -(d["r"] - d["drift"])
    d["tot_short"] = -d["r"]
    neg = d[d["f"] < 0].copy()

    def summ(g):
        x = g["ex_short"]
        dd = g.groupby("day")["ex_short"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series({"n": len(x), "mean_ex_short": x.mean(), "t_day": t,
                          "mean_tot_short": g["tot_short"].mean(), "hit": (x > 0).mean()})

    out["all_neg"] = summ(neg)
    out["nonneg_cells"] = summ(d[d["f"] >= 0])
    out["by_trend"] = neg.groupby("tr").apply(summ)
    out["by_agit"] = neg.groupby("ag").apply(summ)
    out["by_trend_agit"] = neg.groupby(["tr", "ag"]).apply(summ)
    out["by_coin"] = neg.groupby("coin").apply(summ)
    out["by_window"] = neg.groupby("w").apply(summ)
    neg["fq"] = pd.qcut(-neg["f"], 5, labels=False, duplicates="drop")
    out["by_forecast_quintile"] = neg.groupby("fq").apply(summ)
    # raw components among falling cells (r28<0), with full history
    fall = d[(d["r28"] < 0) & d["er"].notna()].copy()
    fall["erq"] = pd.qcut(fall["er"], 4, labels=False, duplicates="drop")
    fall["r28q"] = pd.qcut(fall["r28"], 4, labels=False, duplicates="drop")
    out["fall_by_ER_quartile(0=jumpy)"] = fall.groupby("erq").apply(summ)
    out["fall_by_r28_quartile(0=deepest)"] = fall.groupby("r28q").apply(summ)
    # regression of ex_short on er and |r28|
    X = np.column_stack([np.ones(len(fall)), fall["er"], -fall["r28"]])
    y = fall["ex_short"].values
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    s2 = res @ res / (len(y) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["reg_fall_ex_short_on_er_and_depth"] = pd.DataFrame({"beta": beta, "t": beta / se},
                                                             index=["const", "er", "depth"])
    # rises mirror (for context)
    rise = d[(d["r28"] > 0) & d["er"].notna()].copy()
    rise["ex_long"] = d.loc[rise.index, "r"] - d.loc[rise.index, "drift"]
    rise["erq"] = pd.qcut(rise["er"], 4, labels=False, duplicates="drop")
    out["rise_ex_long_by_ER_quartile"] = rise.groupby("erq")["ex_long"].agg(["count", "mean"])
    # 7-day horizon on negative cells
    n7 = neg.dropna(subset=["r7"])
    out["neg_7day_mean_short_raw"] = float((-n7["r7"]).mean())
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    hold = {}
    for coin, wins in data["bars"].items():
        for H in (3, 5, 10, 20):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            hold[(coin, H)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd60 = r.rolling(60, min_periods=40).std()
            f5 = (c / c.shift(5) - 1) / sd60
            up20 = (r > 0).astype(float).where(r.notna()).rolling(20, min_periods=20).mean()
            ret20 = c / c.shift(20) - 1
            sc20 = ret20 / sd60
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for H in (3, 5, 10, 20):
                fwd = c.shift(-H) / c - 1
                for i in range(0, len(c) - H, H):
                    if not inreg.iloc[i]:
                        continue
                    rows.append(dict(coin=coin, win=w, H=H, f5=f5.iloc[i], up20=up20.iloc[i],
                                     sc20=sc20.iloc[i], ret20=ret20.iloc[i], fc=b["forecast"].iloc[i],
                                     ex=fwd.iloc[i] - hold[(coin, H)], tot=fwd.iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows).dropna(subset=["ex"])
    def summ(g):
        return pd.Series({"n": len(g), "mean_ex": g["ex"].mean(), "t": g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g))) if len(g) > 2 else np.nan, "mean_tot": g["tot"].mean()})
    out["by_H_all_regime_cases"] = d.groupby("H").apply(summ)
    tab = []
    for H in (3, 5, 10, 20):
        g = d[d.H == H].dropna(subset=["f5", "up20", "sc20"])
        for v in ("f5", "up20", "sc20", "ret20"):
            rho, p = stats.spearmanr(g[v], g["ex"])
            tab.append(dict(H=H, var=v, n=len(g), spearman=rho, p=p))
        # up20 residual on sc20
        X = np.column_stack([np.ones(len(g)), g["sc20"], g["up20"]])
        beta, *_ = np.linalg.lstsq(X, g["ex"].values, rcond=None)
        res = g["ex"].values - X @ beta
        s2 = res @ res / (len(g) - 3)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        tab.append(dict(H=H, var="up20|sc20 coef_t", n=len(g), spearman=beta[2], p=beta[2] / se[2]))
    out["correlations"] = pd.DataFrame(tab)
    g = d[d.H == 10].dropna(subset=["f5", "up20"]).copy()
    g["q_f5"] = pd.qcut(g["f5"], 5, labels=False, duplicates="drop")
    g["q_up20"] = pd.qcut(g["up20"].rank(method="first"), 4, labels=False)
    out["H10_by_f5_quintile"] = g.groupby("q_f5").apply(summ)
    out["H10_by_up20_quartile"] = g.groupby("q_up20").apply(summ).join(g.groupby("q_up20")["up20"].mean())
    out["H10_by_coin"] = g.groupby("coin").apply(summ)
    out["H10_by_year"] = g.groupby("year").apply(summ)
    g5 = d[d.H == 5].dropna(subset=["f5", "up20"]).copy()
    g5["q_f5"] = pd.qcut(g5["f5"], 5, labels=False, duplicates="drop")
    out["H5_by_f5_quintile"] = g5.groupby("q_f5").apply(summ)
    return out

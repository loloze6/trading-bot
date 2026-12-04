def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            rng = (h - l)
            b["rr"] = rng / rng.rolling(20).mean()
            b["clv"] = (c - l) / rng.replace(0, np.nan)
            b["r1"] = c.pct_change()
            b["volrat"] = b["volume"] / b["volume"].rolling(20).mean()
            b["volrat5"] = b["volume"].rolling(3).mean() / b["volume"].rolling(30).mean()
            b["f2"] = c.shift(-2) / c - 1
            b["f4"] = c.shift(-4) / c - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["fc"] = b["forecast"]
            b["coin"] = coin; b["win"] = w
            b["grid2"] = (np.arange(len(b)) % 2 == 0)
            b["grid4"] = (np.arange(len(b)) % 4 == 0)
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    dr2 = d[d.grid2 & d.f2.notna()].groupby("coin")["f2"].mean()
    dr4 = d[d.grid4 & d.f4.notna()].groupby("coin")["f4"].mean()
    d["x2"] = d["f2"] - d["coin"].map(dr2)
    d["x4"] = d["f4"] - d["coin"].map(dr4)
    out = {}
    R2 = d[d.inreg & d.grid2 & d.x2.notna()].copy()
    R4 = d[d.inreg & d.grid4 & d.x4.notna()].copy()
    def ct(s, x):
        s = s[s[x].notna()]
        g = s.groupby("day")[x].sum() - s.groupby("day")[x].size()*s[x].mean()
        se = np.sqrt((g**2).sum())/len(s)
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean": s[x].mean(), "t_day": s[x].mean()/se if se>0 else np.nan})
    out["corr rr volrat clv r1"] = R2[["rr","volrat","volrat5","clv","r1","fc"]].corr(method="spearman")
    # volume ratio tercile x rr tercile
    s = R2.dropna(subset=["rr","volrat"]).copy()
    s["rrT"] = pd.qcut(s.rr.rank(method="first"),3,labels=False)
    s["vT"] = pd.qcut(s.volrat.rank(method="first"),3,labels=False)
    out["x2 by rr tercile x vol tercile mean"] = s.pivot_table(index="rrT",columns="vT",values="x2",aggfunc="mean")
    out["x2 by rr tercile x vol tercile n"] = s.pivot_table(index="rrT",columns="vT",values="x2",aggfunc="size")
    # partial: regress x2 on ranks
    s2 = R2.dropna(subset=["rr","volrat","clv"]).copy()
    X = np.column_stack([np.ones(len(s2))]+[stats.rankdata(s2[c])/len(s2)-0.5 for c in ["rr","volrat","clv"]])
    beta, *_ = np.linalg.lstsq(X, s2["x2"].values, rcond=None)
    res = s2["x2"].values - X@beta
    cov = np.linalg.inv(X.T@X)*(res@res)/(len(s2)-4)
    out["ols x2 on ranks rr volrat clv"] = pd.DataFrame({"beta":beta,"t":beta/np.sqrt(np.diag(cov))},index=["c","rr","volrat","clv"])
    # volrat quintile, day-clustered, x2 and x4
    for nm, R, x in [("x2", R2, "x2"), ("x4", R4, "x4")]:
        for col in ["volrat","volrat5","rr"]:
            q = R.dropna(subset=[col]).copy()
            q["b"] = pd.qcut(q[col].rank(method="first"),5,labels=False)
            out[f"{nm} by {col} (day t)"] = q.groupby("b").apply(lambda g: ct(g, x))
    # within forecast>0 cases
    P = R2[R2.fc > 0].dropna(subset=["volrat"]).copy()
    P["b"] = pd.qcut(P.volrat.rank(method="first"),3,labels=False)
    out["fc>0: x2 by volrat tercile"] = P.groupby("b").apply(lambda g: ct(g,"x2"))
    out["fc==0: x2 by volrat tercile"] = (lambda Z: Z.groupby(pd.qcut(Z.volrat.rank(method="first"),3,labels=False)).apply(lambda g: ct(g,"x2")))(R2[R2.fc==0].dropna(subset=["volrat"]))
    out["x2 by volrat tercile by coin"] = s.pivot_table(index="coin",columns="vT",values="x2",aggfunc="mean")
    return out

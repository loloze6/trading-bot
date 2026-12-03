def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cl"] = (b["close"] - b["low"]) / rng
            b["up"] = (b["close"] > b["open"]).astype(int)
            b["ret1"] = b["close"].pct_change()
            for h in (1, 2, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["volr"] = b["ret1"].rolling(20).std()
            b["rngr"] = (rng / b["close"]) / (rng / b["close"]).rolling(20).median()
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    rc = d[d["rc"]].copy()
    out = {}
    out["rc bars per coin"] = rc.groupby("coin").size()
    def grid(df, h):
        return df[df["pos"] % h == 0].dropna(subset=[f"f{h}", "cl"])
    # by horizon: quintile of close location (global), mean fwd return, and corr t
    res = []
    for h in (1, 2, 3, 5, 10):
        g = grid(rc, h).copy()
        g["q"] = pd.qcut(g["cl"], 5, labels=False, duplicates="drop")
        m = g.groupby("q")[f"f{h}"].mean()
        top = g[g.q == 4][f"f{h}"]; bot = g[g.q == 0][f"f{h}"]
        t = stats.ttest_ind(top, bot, equal_var=False).statistic
        r, p = stats.pearsonr(g["cl"], g[f"f{h}"])
        res.append(dict(h=h, n=len(g), q0=m.get(0), q1=m.get(1), q2=m.get(2), q3=m.get(3), q4=m.get(4), t_top_bot=t, corr=r, corr_p=p))
    out["by horizon, quintiles of close loc"] = pd.DataFrame(res)
    g = grid(rc, 2).copy()
    g["q"] = pd.qcut(g["cl"], 3, labels=["low", "mid", "high"])
    def tt(df):
        a = df[df.q == "high"]["f2"]; c = df[df.q == "low"]["f2"]
        return pd.Series(dict(n=len(df), low=c.mean(), mid=df[df.q == "mid"]["f2"].mean(), high=a.mean(),
                              diff=a.mean() - c.mean(), t=stats.ttest_ind(a, c, equal_var=False).statistic if len(a) > 2 and len(c) > 2 else np.nan))
    out["2d by coin"] = g.groupby("coin").apply(tt)
    out["2d by year"] = g.groupby("year").apply(tt)
    out["2d by up/down day"] = g.groupby("up").apply(tt)
    g["bigrange"] = (g["rngr"] > 1).astype(int)
    out["2d by range above 20d median"] = g.groupby("bigrange").apply(tt)
    g["ret_q"] = pd.qcut(g["ret1"], 3, labels=["dn", "flat", "upday"])
    out["2d by day return tercile"] = g.groupby("ret_q").apply(tt)
    # regression on cl controlling day return
    gg = g.dropna(subset=["ret1"])
    X = np.column_stack([np.ones(len(gg)), gg["cl"], gg["ret1"]])
    beta, *_ = np.linalg.lstsq(X, gg["f2"].values, rcond=None)
    resid = gg["f2"].values - X @ beta
    s2 = resid @ resid / (len(gg) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["2d OLS f2 ~ cl + ret1"] = pd.DataFrame(dict(beta=beta, t=beta / se), index=["const", "cl", "ret1"])
    # all regimes for comparison
    a = grid(d, 2).copy()
    a["reg"] = a["regime_trend"] + "_" + a["regime_agitation"]
    a["q"] = pd.qcut(a["cl"], 3, labels=["low", "mid", "high"])
    out["2d all regimes"] = a.groupby("reg").apply(tt)
    return out

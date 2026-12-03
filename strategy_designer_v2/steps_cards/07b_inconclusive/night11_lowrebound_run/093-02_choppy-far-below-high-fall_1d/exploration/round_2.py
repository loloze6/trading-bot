import pandas as pd, numpy as np
from scipy import stats

def clustered_t(x, y, groups):
    x = np.asarray(x, float); y = np.asarray(y, float)
    X = np.column_stack([np.ones(len(x)), x])
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    e = y - X @ b
    XtXi = np.linalg.inv(X.T @ X)
    meat = np.zeros((2, 2))
    g = pd.Series(range(len(x))).groupby(np.asarray(groups)).indices
    G = len(g)
    for idx in g.values():
        s = X[idx].T @ e[idx]
        meat += np.outer(s, s)
    n = len(x)
    V = XtXi @ meat @ XtXi * (G/(G-1)) * ((n-1)/(n-2))
    return b[1], b[1]/np.sqrt(V[1, 1]), G

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; n = len(c)
            hi30 = pd.Series(c).rolling(30, min_periods=1).max().values
            dist = c / hi30 - 1
            col = "debug_info.components.dist_high.post_pipeline_value"
            fc = df[col].values if col in df else np.full(n, np.nan)
            reg = df["regime"].values
            ts = pd.to_datetime(df["timestamp"])
            # 60-day return for trend strength
            r60 = pd.Series(c).pct_change(60).values
            r10 = pd.Series(c).pct_change(10).values
            for h in [5, 10]:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                     ret=c[i+h]/c[i]-1, dist=dist[i], fc=fc[i], choppy=(reg[i] == "unknown"),
                                     r10=r10[i]))
    R = pd.DataFrame(rows)
    R["drift"] = R.groupby(["coin", "h"])["ret"].transform("mean")
    R["ex"] = R["ret"] - R["drift"]
    out = {}
    res = []
    for h in [5, 10]:
        g = R[(R.h == h) & R.choppy]
        for xname in ["dist", "fc"]:
            gg = g.dropna(subset=[xname, "ex"])
            s, t, G = clustered_t(gg[xname], gg["ex"], gg["day"])
            res.append(dict(h=h, x=xname, n=len(gg), days=G, slope=s, t=t))
        # winsorised ex
        gg = g.dropna(subset=["dist"]).copy()
        lo, hi = gg["ex"].quantile([0.025, 0.975])
        gg["exw"] = gg["ex"].clip(lo, hi)
        s, t, G = clustered_t(gg["dist"], gg["exw"], gg["day"])
        res.append(dict(h=h, x="dist_winsor", n=len(gg), days=G, slope=s, t=t))
        # without DOGE
        gg = g[g.coin != "DOGEUSD"].dropna(subset=["dist"])
        s, t, G = clustered_t(gg["dist"], gg["ex"], gg["day"])
        res.append(dict(h=h, x="dist_noDOGE", n=len(gg), days=G, slope=s, t=t))
        # deep half only (short side)
        med = g["dist"].median()
        gg = g[g["dist"] <= med].dropna(subset=["dist"])
        s, t, G = clustered_t(gg["dist"], gg["ex"], gg["day"])
        res.append(dict(h=h, x="dist_deephalf", n=len(gg), days=G, slope=s, t=t))
        gg = g[g["dist"] > med].dropna(subset=["dist"])
        s, t, G = clustered_t(gg["dist"], gg["ex"], gg["day"])
        res.append(dict(h=h, x="dist_nearhalf", n=len(gg), days=G, slope=s, t=t))
    out["slopes"] = pd.DataFrame(res)
    g5 = R[(R.h == 5) & R.choppy].dropna(subset=["dist", "fc"])
    out["corr_dist_fc"] = float(np.corrcoef(g5["dist"], g5["fc"])[0, 1])
    g5 = g5.copy()
    g5["qf"] = pd.qcut(g5["fc"].rank(method="first"), 3, labels=False)
    out["choppy5_by_fc_third"] = g5.groupby("qf").agg(n=("ex", "size"), fc=("fc", "mean"), dist=("dist", "mean"),
        ex=("ex", "mean"), med_ex=("ex", "median"))
    g5["qd"] = pd.qcut(g5["dist"].rank(method="first"), 3, labels=False)
    out["choppy5_by_dist_third"] = g5.groupby("qd").agg(n=("ex", "size"), dist=("dist", "mean"),
        ex=("ex", "mean"), med_ex=("ex", "median"), share_neg=("ex", lambda x: (x < 0).mean()))
    a = g5[g5.qd == 0]["ex"]; b = g5[g5.qd == 2]["ex"]
    out["deep_minus_near_dist_welch_t"] = float(stats.ttest_ind(a, b, equal_var=False).statistic)
    a = g5[g5.qf == 0]["ex"]; b = g5[g5.qf == 2]["ex"]
    out["deep_minus_near_fc_welch_t"] = float(stats.ttest_ind(a, b, equal_var=False).statistic)
    return out

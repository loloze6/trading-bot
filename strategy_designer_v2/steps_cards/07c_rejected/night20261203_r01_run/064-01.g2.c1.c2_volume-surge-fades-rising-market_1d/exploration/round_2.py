import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            v = b["volume"].astype(float)
            lr = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            z = (lr - lr.rolling(60, min_periods=20).mean()) / lr.rolling(60, min_periods=20).std()
            n = len(b)
            reg = b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)
            for h in [5, 10]:
                fwd = b["close"].shift(-h) / b["close"] - 1
                for i in range(0, n, h):
                    rows.append(dict(coin=coin, w=w, h=h, ts=b["timestamp"].iloc[i],
                                     lr=lr.iloc[i], z=z.iloc[i], fc=b["forecast"].iloc[i],
                                     fwd=fwd.iloc[i], reg=reg.iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    out = {}

    def clus_t(g, x):
        g = g.dropna(subset=[x])
        X = np.column_stack([np.ones(len(g)), g[x].values]); y = g["ex"].values
        XtX = np.linalg.inv(X.T @ X); b = XtX @ X.T @ y; e = y - X @ b
        meat = np.zeros((2, 2))
        for _, idx in g.reset_index(drop=True).groupby("day").groups.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        V = XtX @ meat @ XtX
        return b[1], b[1] / np.sqrt(V[1, 1]), len(g)

    res = []
    for (h, r), g in df.groupby(["h", "reg"]):
        g = g.dropna(subset=["lr"])
        if len(g) < 20: continue
        sl, t, n = clus_t(g, "lr")
        sz, tz, nz = clus_t(g, "z")
        rho = stats.spearmanr(g["lr"], g["ex"]).correlation
        res.append(dict(h=h, reg=r, n=n, slope_lr=sl, t_lr=t, slope_z=sz, t_z=tz, spearman=rho))
    out["by_regime"] = pd.DataFrame(res)

    ra = df[(df.reg == "rising_agitated")].dropna(subset=["lr"]).copy()
    # winsorised lr slope and quintiles with t
    res = []
    for h, g in ra.groupby("h"):
        q = pd.qcut(g["lr"], 5, labels=False)
        for k, gg in g.groupby(q):
            res.append(dict(h=h, q=k, n=len(gg), lr_mean=gg["lr"].mean(), ex=gg["ex"].mean(),
                            t=gg["ex"].mean() / (gg["ex"].std() / np.sqrt(len(gg))),
                            fwd=gg["fwd"].mean(), share_down=(gg["fwd"] < 0).mean()))
    out["ra_quintiles"] = pd.DataFrame(res)
    # trimmed: drop top/bottom 5% of ex
    res = []
    for h, g in ra.groupby("h"):
        lo, hi = g["ex"].quantile([0.05, 0.95])
        gg = g[(g.ex > lo) & (g.ex < hi)]
        s = stats.linregress(gg["lr"], gg["ex"])
        res.append(dict(h=h, n=len(gg), slope=s.slope, t=s.slope / s.stderr))
    out["ra_trimmed"] = pd.DataFrame(res)
    # z vs lr correlation in RA, and short side (lr>0) magnitude grading
    res = []
    for h, g in ra.groupby("h"):
        gp = g[g.lr > 0]
        s = stats.linregress(gp["lr"], gp["ex"]) if len(gp) > 5 else None
        res.append(dict(h=h, corr_lr_z=g[["lr", "z"]].corr().iloc[0, 1],
                        corr_lr_fc=g[["lr", "fc"]].corr().iloc[0, 1],
                        n_grown=len(gp), slope_grown=s.slope if s else np.nan,
                        t_grown=s.slope / s.stderr if s else np.nan,
                        fwd_grown=gp["fwd"].mean(), fwd_top_half_grown=gp[gp.lr > gp.lr.median()]["fwd"].mean()))
    out["ra_short_side"] = pd.DataFrame(res)
    # by window for h=5
    res = []
    for wv, g in ra[ra.h == 5].groupby("w"):
        if len(g) >= 6:
            s = stats.linregress(g["lr"], g["ex"])
            res.append(dict(w=wv, n=len(g), slope=s.slope, mean_lr=g["lr"].mean(), mean_ex=g["ex"].mean()))
    out["ra_h5_by_window"] = pd.DataFrame(res)
    return out

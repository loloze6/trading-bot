import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            v = b["volume"].astype(float)
            lr = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            z365 = (lr - lr.rolling(365, min_periods=120).mean()) / lr.rolling(365, min_periods=120).std()
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in [3, 5, 10, 20]:
                fwd = b["close"].shift(-h) / b["close"] - 1
                for i in range(0, n, h):
                    rows.append(dict(coin=coin, w=w, h=h, ts=b["timestamp"].iloc[i], lr=lr.iloc[i],
                                     z365=z365.iloc[i], fwd=fwd.iloc[i], ra=bool(ra.iloc[i])))
    df = pd.DataFrame(rows).dropna(subset=["fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    out = {}

    def clus(g, x, y="ex"):
        g = g.dropna(subset=[x, y]).reset_index(drop=True)
        if len(g) < 8: return np.nan, np.nan, len(g)
        X = np.column_stack([np.ones(len(g)), g[x].values]); Y = g[y].values
        XtX = np.linalg.inv(X.T @ X); bb = XtX @ X.T @ Y; e = Y - X @ bb
        meat = np.zeros((2, 2))
        for _, idx in g.groupby("day").groups.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        V = XtX @ meat @ XtX
        return bb[1], bb[1] / np.sqrt(V[1, 1]), len(g)

    ra = df[df.ra].dropna(subset=["lr"])
    gr = ra[ra.lr > 0]
    res = []
    for h, g in gr.groupby("h"):
        s, t, n = clus(g, "lr")
        s2, t2, _ = clus(g, "lr", "fwd")
        lo = g[g.lr <= g.lr.median()]; hi = g[g.lr > g.lr.median()]
        res.append(dict(h=h, n=n, days=g.day.nunique(), slope_ex=s, t_clu=t, slope_fwd=s2, t_fwd=t2,
                        fwd_low_half=lo.fwd.mean(), fwd_high_half=hi.fwd.mean(),
                        welch=stats.ttest_ind(hi.ex, lo.ex, equal_var=False).statistic))
    out["grown_side_by_h"] = pd.DataFrame(res)
    res = []
    for (h, c), g in gr[gr.h.isin([5, 10])].groupby(["h", "coin"]):
        res.append(dict(h=h, coin=c, n=len(g), slope=clus(g, "lr")[0], mean_fwd=g.fwd.mean()))
    out["grown_by_coin"] = pd.DataFrame(res)
    res = []
    for (h, y), g in gr[gr.h.isin([5, 10])].groupby(["h", "year"]):
        res.append(dict(h=h, year=y, n=len(g), slope=clus(g, "lr")[0], mean_fwd=g.fwd.mean()))
    out["grown_by_year"] = pd.DataFrame(res)
    # whole-range with z365 instead of 60-window z
    res = []
    for h, g in ra.groupby("h"):
        s, t, n = clus(g, "z365"); s1, t1, n1 = clus(g, "lr")
        res.append(dict(h=h, n=n, slope_z365=s, t_z365=t, n_lr=n1, slope_lr=s1, t_lr=t1))
    out["ra_z365_vs_lr"] = pd.DataFrame(res)
    # rising calm, grown side for comparison
    rc = df[(~df.ra)].dropna(subset=["lr"])
    res = []
    for h, g in rc[rc.lr > 0].groupby("h"):
        s, t, n = clus(g, "lr"); res.append(dict(h=h, n=n, slope=s, t=t))
    out["not_ra_grown"] = pd.DataFrame(res)
    return out

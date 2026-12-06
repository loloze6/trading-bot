import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [10, 20]
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            hi = c.rolling(20, min_periods=20).max()
            r = c.pct_change()
            vol = r.rolling(30, min_periods=30).std()
            slip = (c - hi) / hi / vol
            usual = {h: None for h in H}
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            for h in H:
                for i in range(0, len(df) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=day[i], rc=bool(rc[i]),
                                     fc=df["forecast"].iloc[i], slip=slip.iloc[i],
                                     adj=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]))
    R = pd.DataFrame(rows)
    rcR = R[R.rc].dropna(subset=["slip", "adj"])
    out = {}
    def clus(g, xcol):
        g = g.dropna(subset=[xcol, "adj"])
        x = g[xcol].values; y = g["adj"].values
        if len(g) < 8 or np.std(x) == 0:
            return pd.Series(dict(n=len(g)))
        X = np.column_stack([np.ones(len(x)), x])
        b = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for d, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        V = XtXi @ meat @ XtXi
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), slope=b[1], t_clustered=b[1] / np.sqrt(V[1, 1]),
                              corr=np.corrcoef(x, y)[0, 1]))
    rcR = rcR.assign(depth=-rcR["slip"], absfc=rcR["fc"].abs())
    res = {}
    for h in H:
        g = rcR[rcR.h == h]
        res[f"h{h} raw depth"] = clus(g, "depth")
        res[f"h{h} abs forecast"] = clus(g, "absfc")
    out["rc slope: raw depth vs forecast, clustered"] = pd.DataFrame(res).T
    g20 = rcR[rcR.h == 20]
    out["rc h20 corr depth vs absfc"] = float(np.corrcoef(g20["depth"], g20["absfc"])[0, 1])
    rows2 = []
    for h in H:
        g = rcR[rcR.h == h]
        for name, m in [("depth<=2", g.depth <= 2), ("depth 2-3", (g.depth > 2) & (g.depth <= 3)), ("depth>3", g.depth > 3), ("depth>2", g.depth > 2)]:
            s = g[m]["adj"]
            rows2.append(dict(h=h, group=name, n=len(s), days=g[m]["day"].nunique(), mean_adj=s.mean(),
                              t=stats.ttest_1samp(s, 0).statistic if len(s) > 2 else np.nan,
                              share_neg=(s < 0).mean()))
    out["rc by depth group"] = pd.DataFrame(rows2)
    g = rcR[rcR.h == 10]
    gd = g[g.depth > 2]
    out["rc h10 depth>2 by coin"] = gd.groupby("coin")["adj"].agg(["size", "mean"])
    gd = rcR[(rcR.h == 20) & (rcR.depth > 3)]
    out["rc h20 depth>3 by coin"] = gd.groupby("coin")["adj"].agg(["size", "mean"])
    # forecast bins at h20
    g = rcR[rcR.h == 20].copy()
    g["fbin"] = pd.cut(g["absfc"], [-0.01, 5, 10, 15, 20.01])
    out["rc h20 by abs forecast bin"] = g.groupby("fbin").agg(n=("adj", "size"), mean_adj=("adj", "mean"), mean_depth=("depth", "mean"))
    return out

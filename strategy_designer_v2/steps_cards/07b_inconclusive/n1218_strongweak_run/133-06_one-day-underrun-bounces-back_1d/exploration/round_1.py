import numpy as np, pandas as pd

def _clustered(x, y, g):
    d = pd.DataFrame({"x": x, "y": y, "g": g}).dropna()
    if len(d) < 30:
        return np.nan, np.nan, len(d)
    X = np.column_stack([np.ones(len(d)), d.x.values])
    b, *_ = np.linalg.lstsq(X, d.y.values, rcond=None)
    e = d.y.values - X @ b
    XtX = np.linalg.inv(X.T @ X)
    S = np.zeros((2, 2))
    for _, idx in d.groupby("g").indices.items():
        s = X[idx].T @ e[idx]
        S += np.outer(s, s)
    G = d.g.nunique()
    V = XtX @ S @ XtX * G / max(G - 1, 1)
    return b[1], b[1] / np.sqrt(V[1, 1]), len(d)

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            oc = [c for c in b.columns if c.startswith("other_close_")]
            c = b["close"].astype(float)
            others = b[oc].astype(float)
            r1 = c.pct_change()
            o1 = others.pct_change().mean(axis=1)
            for h in [1, 2, 3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                ofwd = (others.shift(-h) / others - 1).mean(axis=1)
                for p in range(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b.timestamp.iloc[p])[:10],
                                     lag=-(r1.iloc[p] - o1.iloc[p]), f=b.forecast.iloc[p],
                                     fwd=fwd.iloc[p], rel=fwd.iloc[p] - ofwd.iloc[p], mkt1=o1.iloc[p],
                                     tr=b.regime_trend.iloc[p], ag=b.regime_agitation.iloc[p],
                                     year=str(b.timestamp.iloc[p])[:4]))
    d = pd.DataFrame(rows)
    d["dm"] = d.fwd - d.groupby(["coin", "h"]).fwd.transform("mean")
    out = {}
    hr = []
    for h, g in d.groupby("h"):
        s1 = _clustered(g.f, g.dm, g.day)
        s2 = _clustered(g.lag, g.dm, g.day)
        s3 = _clustered(g.lag, g.rel, g.day)
        pos = g[g.lag > 0]
        s4 = _clustered(pos.lag, pos.dm, pos.day)
        neg = g[g.lag < 0]
        s5 = _clustered(-neg.lag, neg.dm, neg.day)
        hr.append(dict(h=h, slope_fc=s1[0], t_fc=s1[1], t_lag_dm=s2[1], t_lag_rel=s3[1],
                       t_lagpos_only=s4[1], t_leaders_carry=s5[1], n=s1[2]))
    out["by_horizon"] = pd.DataFrame(hr)
    g2 = d[d.h == 2].copy()
    g2["q"] = pd.qcut(g2.lag, 10, labels=False, duplicates="drop")
    out["h2_lag_deciles"] = g2.groupby("q").agg(lag=("lag", "mean"), dm=("dm", "mean"), rel=("rel", "mean"), n=("dm", "size"))
    for key in ["tr", "ag", "coin", "year"]:
        r = []
        for k, g in g2.groupby(key):
            s = _clustered(g.lag, g.dm, g.day); s2 = _clustered(g.lag, g.rel, g.day)
            r.append(dict(k=k, slope=s[0], t_dm=s[1], t_rel=s2[1], n=s[2]))
        out["h2_by_" + key] = pd.DataFrame(r)
    g2["mk"] = np.where(g2.mkt1 < 0, "group_down", "group_up")
    r = []
    for k, g in g2.groupby("mk"):
        s = _clustered(g.lag, g.dm, g.day); s2 = _clustered(g.lag, g.rel, g.day)
        r.append(dict(k=k, slope=s[0], t_dm=s[1], t_rel=s2[1], n=s[2]))
    out["h2_by_group_day"] = pd.DataFrame(r)
    return out

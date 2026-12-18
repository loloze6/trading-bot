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
    h = 2
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            oc = [c for c in b.columns if c.startswith("other_close_")]
            c = b["close"].astype(float)
            others = b[oc].astype(float)
            r1 = c.pct_change()
            o1 = others.pct_change().mean(axis=1)
            fwd = c.shift(-h) / c - 1
            ofwd = (others.shift(-h) / others - 1).mean(axis=1)
            for p in range(0, len(b) - h, h):
                rows.append(dict(coin=coin, w=w, day=str(b.timestamp.iloc[p])[:10],
                                 lag=-(r1.iloc[p] - o1.iloc[p]), f=b.forecast.iloc[p],
                                 fwd=fwd.iloc[p], rel=fwd.iloc[p] - ofwd.iloc[p], mkt1=o1.iloc[p],
                                 ofwd=ofwd.iloc[p],
                                 tr=b.regime_trend.iloc[p], ag=b.regime_agitation.iloc[p],
                                 year=str(b.timestamp.iloc[p])[:4]))
    d = pd.DataFrame(rows)
    d["dm"] = d.fwd - d.groupby("coin").fwd.transform("mean")
    d["wn"] = d.w.str[1:].astype(int)
    out = {}
    dn = d[d.mkt1 < 0]; up = d[d.mkt1 >= 0]
    r = []
    for name, g in [("down", dn), ("up", up)]:
        a = _clustered(g.f, g.dm, g.day); b2 = _clustered(g.f, g.rel, g.day)
        gp = g[g.lag > 0]
        c2 = _clustered(gp.lag, gp.dm, gp.day)
        e = _clustered(g.f, g.ofwd, g.day)
        r.append(dict(k=name, slope_f=a[0], t_f_dm=a[1], t_f_rel=b2[1], t_lagpos_dm=c2[1],
                      t_f_on_group_fwd=e[1], n=a[2], days=g.day.nunique()))
    out["forecast_by_group_day"] = pd.DataFrame(r)
    dn = dn.copy()
    dn["q"] = pd.qcut(dn.lag, 5, labels=False, duplicates="drop")
    out["down_lag_quintiles"] = dn.groupby("q").agg(lag=("lag", "mean"), dm=("dm", "mean"), rel=("rel", "mean"), n=("dm", "size"))
    dn["mq"] = pd.qcut(dn.mkt1, 3, labels=["big_fall", "mid_fall", "small_fall"])
    r = []
    for k, g in dn.groupby("mq", observed=True):
        s = _clustered(g.lag, g.dm, g.day); s2 = _clustered(g.lag, g.rel, g.day)
        r.append(dict(k=k, mkt=g.mkt1.mean(), slope=s[0], t_dm=s[1], t_rel=s2[1], n=s[2]))
    out["down_by_group_fall_size"] = pd.DataFrame(r)
    for key in ["year", "tr", "ag", "coin"]:
        r = []
        for k, g in dn.groupby(key):
            s = _clustered(g.lag, g.dm, g.day); s2 = _clustered(g.lag, g.rel, g.day)
            r.append(dict(k=k, slope=s[0], t_dm=s[1], t_rel=s2[1], n=s[2]))
        out["down_by_" + key] = pd.DataFrame(r)
    r = []
    for k, g in dn.groupby(np.where(dn.wn <= 9, "w1-9", "w10-18")):
        s = _clustered(g.lag, g.dm, g.day)
        r.append(dict(k=k, slope=s[0], t=s[1], n=s[2]))
    out["down_by_window_half"] = pd.DataFrame(r)
    # interaction test on full sample
    d["lagxdown"] = d.lag * (d.mkt1 < 0)
    s = _clustered(d.lagxdown, d.dm, d.day)
    out["interaction_lag_on_down_days_only"] = pd.Series(dict(slope=s[0], t=s[1], n=s[2]))
    return out

def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            lr = np.r_[np.nan, np.diff(np.log(c))]
            for h in (7, 14, 28):
                for i in range(0, n, h):
                    if i + h >= n or i < 28:
                        continue
                    net = np.log(c[i] / c[i-28])
                    path = np.nansum(np.abs(lr[i-27:i+1]))
                    er = net / path if path > 0 else np.nan
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     ret28=c[i]/c[i-28]-1, er=er, fwd=c[i+h]/c[i]-1,
                                     ag=b["regime_agitation"].iloc[i], tr=b["regime_trend"].iloc[i]))
    d = pd.DataFrame(rows)
    d["exc"] = d["fwd"] - d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["sig"] = d["ret28"] * d["er"].abs()
    d["dn"] = (-d["sig"]).clip(lower=0)   # fall strength x smoothness, >=0
    d["dnz"] = d.groupby(["coin", "h"])["dn"].transform(lambda s: s / s[s > 0].std())
    d["up"] = d["sig"].clip(lower=0)
    d["upz"] = d.groupby(["coin", "h"])["up"].transform(lambda s: s / s[s > 0].std())

    def clslope(g, x):
        g = g.dropna(subset=[x, "exc"]).reset_index(drop=True)
        if len(g) < 20: return (np.nan, np.nan, len(g), g["day"].nunique())
        X = np.c_[np.ones(len(g)), g[x].values]; y = g["exc"].values
        XtX = np.linalg.inv(X.T @ X); bta = XtX @ X.T @ y; e = y - X @ bta
        meat = np.zeros((2, 2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        V = XtX @ meat @ XtX
        return (bta[1], bta[1] / np.sqrt(V[1, 1]), len(g), g["day"].nunique())

    out = {}
    res = []
    for h in (7, 14, 28):
        dh = d[d.h == h]
        for name, g in [("all", dh), ("agitated", dh[dh.ag == "agitated"]), ("calm", dh[dh.ag == "calm"])]:
            for x in ("dnz", "upz"):
                s, t, n, nd = clslope(g, x)
                res.append(dict(h=h, grp=name, x=x, slope=s, t=t, n=n, days=nd))
    out["fall_vs_rise_grading"] = pd.DataFrame(res)

    dh = d[(d.h == 14) & (d.ret28 < 0)].copy()
    # smoothness given size on falls: regress exc on |ret28| and |er|
    g = dh.dropna(subset=["er", "exc"])
    X = np.c_[np.ones(len(g)), g.ret28.abs(), g.er.abs()]; y = g.exc.values
    b_ = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ b_
    XtX = np.linalg.inv(X.T @ X); meat = np.zeros((3, 3))
    for _, idx in g.reset_index(drop=True).groupby("day").indices.items():
        s = X[idx].T @ e[idx]; meat += np.outer(s, s)
    se = np.sqrt(np.diag(XtX @ meat @ XtX))
    out["h14_falls_size_and_smooth"] = pd.DataFrame(dict(coef=b_, t=b_ / se), index=["const", "abs_ret28", "abs_er"])

    d14 = d[d.h == 14].copy(); d14["yr"] = d14.day.str[:4]
    res = []
    for yr, g in d14.groupby("yr"):
        s, t, n, nd = clslope(g, "dnz"); res.append(dict(yr=yr, slope=s, t=t, n=n))
    out["h14_dn_by_year"] = pd.DataFrame(res)
    res = []
    for cn, g in d14.groupby("coin"):
        s, t, n, nd = clslope(g, "dnz"); res.append(dict(coin=cn, slope=s, t=t, n=n))
    out["h14_dn_by_coin"] = pd.DataFrame(res)
    res = []
    for tr, g in d14.groupby("tr"):
        s, t, n, nd = clslope(g, "dnz"); res.append(dict(tr=tr, slope=s, t=t, n=n))
    out["h14_dn_by_trend"] = pd.DataFrame(res)
    # tercile of fall strength (among falls), mean exc & total move short side
    f = d14[d14.ret28 < 0].copy()
    f["q"] = pd.qcut(f["dn"], 3, labels=False, duplicates="drop")
    out["h14_falls_terciles"] = f.groupby("q").agg(mean_exc=("exc", "mean"), mean_fwd=("fwd", "mean"), n=("exc", "size"),
                                                    days=("day", "nunique"))
    f2 = f[f.ag == "agitated"]
    out["h14_ag_falls_terciles"] = f2.groupby("q").agg(mean_exc=("exc", "mean"), mean_fwd=("fwd", "mean"), n=("exc", "size"))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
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
                    r7 = c[i] / c[i-7] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     ret28=c[i]/c[i-28]-1, er=er, r7=r7,
                                     fwd=c[i+h]/c[i]-1, ag=b["regime_agitation"].iloc[i],
                                     tr=b["regime_trend"].iloc[i], fc=b["forecast"].iloc[i]))
    d = pd.DataFrame(rows)
    d["exc"] = d["fwd"] - d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["sig"] = d["ret28"] * d["er"].abs()
    d["rz"] = d.groupby(["coin", "h"])["sig"].transform(lambda s: (s - s.mean()) / s.std())

    def clslope(g, x="rz"):
        g = g.dropna(subset=[x, "exc"])
        if len(g) < 20: return (np.nan, np.nan, len(g))
        X = np.c_[np.ones(len(g)), g[x].values]; y = g["exc"].values
        XtX = np.linalg.inv(X.T @ X); bta = XtX @ X.T @ y; e = y - X @ bta
        meat = np.zeros((2, 2))
        for _, idx in g.reset_index(drop=True).groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        V = XtX @ meat @ XtX
        return (bta[1], bta[1] / np.sqrt(V[1, 1]), len(g))

    out = {}
    res = []
    for h in (7, 14, 28):
        dh = d[d.h == h]
        for name, g in [("all", dh), ("agitated", dh[dh.ag == "agitated"]), ("calm", dh[dh.ag == "calm"]),
                        ("ag_up", dh[(dh.ag == "agitated") & (dh.ret28 > 0)]),
                        ("ag_down", dh[(dh.ag == "agitated") & (dh.ret28 <= 0)]),
                        ("calm_up", dh[(dh.ag == "calm") & (dh.ret28 > 0)]),
                        ("calm_down", dh[(dh.ag == "calm") & (dh.ret28 <= 0)])]:
            s, t, n = clslope(g)
            res.append(dict(h=h, grp=name, slope=s, t=t, n=n, mean_exc=g["exc"].mean()))
    out["slopes_signal"] = pd.DataFrame(res)
    # smoothness effect controlling return: within rises / falls, ER tercile
    res = []
    for h in (14,):
        dh = d[(d.h == h)].copy()
        dh["side"] = np.where(dh.ret28 > 0, "up", "down")
        dh["erq"] = dh.groupby("side")["er"].transform(lambda s: pd.qcut(s.abs(), 3, labels=False, duplicates="drop"))
        dh["rq"] = dh.groupby("side")["ret28"].transform(lambda s: pd.qcut(s.abs(), 3, labels=False, duplicates="drop"))
        out["h14_side_erq"] = dh.groupby(["side", "erq"])["exc"].agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
        out["h14_side_retq"] = dh.groupby(["side", "rq"])["exc"].agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
        out["h14_ag_side_erq"] = dh.groupby(["ag", "side", "erq"])["exc"].agg(["mean", "count"])
        out["h14_trend"] = dh.groupby(["tr", "side"])["exc"].agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
        res2 = []
        for cn, g in dh.groupby("coin"):
            s, t, n = clslope(g); res2.append(dict(coin=cn, slope=s, t=t, n=n))
        out["h14_coin"] = pd.DataFrame(res2)
        dh["yr"] = dh.day.str[:4]
        res3 = []
        for yr, g in dh.groupby("yr"):
            s, t, n = clslope(g); res3.append(dict(yr=yr, slope=s, t=t, n=n))
        out["h14_year"] = pd.DataFrame(res3)
        dh["erz"] = dh["er"]
        s, t, n = clslope(dh, "erz"); out["h14_signed_er_slope"] = f"{s:.4f} t {t:.2f} n {n}"
    return out

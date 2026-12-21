def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna())
        mu = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            ret1 = pd.Series(c).pct_change()
            sd60 = ret1.rolling(60, min_periods=20).std()
            for h in [1, 2, 3, 5]:
                fwd = np.full(n, np.nan)
                if n > h:
                    fwd[:n-h] = c[h:] / c[:n-h] - 1
                b[f"f{h}"] = fwd - mu * h
            b["z"] = -ret1 / sd60
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(n)
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","win","pos","year","timestamp","forecast","regime_trend","regime_agitation","z","f1","f2","f3","f5"]])
    d = pd.concat(rows, ignore_index=True)
    d["day"] = pd.to_datetime(d["timestamp"]).dt.floor("D")
    cases = d[(d.forecast > 0) & d.f1.notna()].copy()

    def wt(g, col="f1", w=None):
        g = g[g[col].notna()]
        if len(g) < 5: return pd.Series({"n": len(g)})
        wv = g["forecast"] if w is None else pd.Series(1.0, index=g.index)
        m = (g[col]*wv).sum()/wv.sum()
        dev = ((g[col]-m)*wv).groupby(g["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev**2).sum()*G/(G-1))/wv.sum()
        return pd.Series({"n": len(g), "days": G, "mean": m, "t": m/se})
    out = {}
    out["all_w"] = wt(cases)
    out["all_unw"] = wt(cases, w=1)
    out["by_coin"] = cases.groupby("coin").apply(wt).round(4)
    out["by_year"] = cases.groupby("year").apply(wt).round(4)
    out["by_agit"] = cases.groupby("regime_agitation").apply(wt).round(4)
    cases["zbin"] = pd.cut(cases["z"], [0, 0.5, 1, 1.5, 2, 3, 100])
    out["by_zbin_unw"] = cases.groupby("zbin").apply(lambda g: wt(g, w=1)).round(4)
    cases["fq"] = pd.qcut(cases["forecast"].rank(method="first"), 5, labels=False)
    out["by_fq_unw"] = cases.groupby("fq").apply(lambda g: wt(g, w=1)).round(4)
    # horizons, non-overlapping grid
    hz = {}
    for h in [1,2,3,5]:
        g = cases[cases.pos % h == 0]
        hz[h] = wt(g, col=f"f{h}")
    out["horizons_w"] = pd.DataFrame(hz).T.round(4)
    # choppy down days, all (not just forecast>0), by z bin
    ch = d[(d.regime_trend=="choppy") & (d.z>0) & d.f1.notna()].copy()
    ch["zbin"] = pd.cut(ch["z"], [0, 0.5, 1, 1.5, 2, 3, 100])
    out["choppy_down_zbin"] = ch.groupby("zbin").apply(lambda g: wt(g, w=1)).round(4)
    ch2 = d[(d.regime_trend=="choppy") & (d.z<0) & d.f1.notna()].copy()
    ch2["zbin"] = pd.cut(-ch2["z"], [0, 0.5, 1, 1.5, 2, 3, 100])
    out["choppy_up_zbin"] = ch2.groupby("zbin").apply(lambda g: wt(g, w=1)).round(4)
    out["share_fc_pos_of_choppy_down"] = float(((ch.forecast>0).mean()))
    return out

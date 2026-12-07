def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allfwd = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            c = b["close"].values; l = b["low"].values
            ts = pd.to_datetime(b["timestamp"])
            r60 = pd.Series(c).pct_change(60).values
            r1 = pd.Series(c).pct_change().values
            sd60 = pd.Series(r1).rolling(60).std().values * np.sqrt(60)
            low30 = pd.Series(l).shift(1).rolling(30).min().values
            pierce = (l < low30) & (c >= low30)
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            for H in [3, 5, 10]:
                fwd = np.full(n, np.nan); fwd[:n-H] = c[H:] / c[:n-H] - 1
                for i in range(n - H):
                    allfwd.setdefault((coin, H, i % H == 0), []).append(fwd[i])
                    rows.append((coin, w, H, i, i % H, ts.iloc[i].normalize(), ts.iloc[i].year, fwd[i], fa[i],
                                 r60[i], r60[i] / sd60[i] if sd60[i] > 0 else np.nan, pierce[i]))
    df = pd.DataFrame(rows, columns=["coin", "w", "H", "i", "off", "day", "year", "fwd", "fa", "r60", "z60", "pierce"])
    df = df.dropna(subset=["fwd", "r60"])
    drift = {(k[0], k[1]): np.nanmean(v) for k, v in allfwd.items() if k[2]}
    df["un"] = df["fwd"] - [drift[(a, h)] for a, h in zip(df.coin, df.H)]
    fa = df[df.fa]

    def tcl(s, d):
        n = len(s); m = s.mean()
        dev = pd.DataFrame({"v": s.values - m, "d": d.values}).groupby("d")["v"].sum()
        G = len(dev)
        if G < 3: return np.nan
        return m / (np.sqrt((dev**2).sum() * G / (G - 1)) / n)

    out = {}
    # grid offset robustness, H=5
    res = []
    for off in range(5):
        g = fa[(fa.H == 5) & (fa.off == off)]
        rho, p = stats.spearmanr(g.r60, g.un)
        lo = g[g.r60 <= g.r60.median()]; hi = g[g.r60 > g.r60.median()]
        res.append(dict(off=off, n=len(g), rho=rho, p=p, un_deep=lo.un.mean(), un_shallow=hi.un.mean(),
                        t_shallow=tcl(hi.un, hi.day), t_deep=tcl(lo.un, lo.day),
                        welch_t=stats.ttest_ind(hi.un, lo.un, equal_var=False).statistic))
    out["off_r60_H5"] = pd.DataFrame(res)
    # horizons, offset 0
    res = []
    for H in [3, 5, 10]:
        g = fa[(fa.H == H) & (fa.off == 0)]
        for var in ["r60", "z60"]:
            gg = g.dropna(subset=[var])
            rho, p = stats.spearmanr(gg[var], gg.un)
            res.append(dict(H=H, var=var, n=len(gg), rho=rho, p=p))
    out["horizons"] = pd.DataFrame(res)
    # tercile by r60, H=5 offset 0, by year and coin sign of rho
    g = fa[(fa.H == 5) & (fa.off == 0)].copy()
    g["t3"] = pd.qcut(g.r60.rank(method="first"), 3, labels=False)
    out["terc_H5"] = g.groupby("t3").apply(lambda x: pd.Series({"n": len(x), "days": x.day.nunique(),
        "r60": x.r60.mean(), "un": x.un.mean(), "t": tcl(x.un, x.day), "hit": (x.fwd > 0).mean()}))
    out["rho_by_year"] = g.groupby("year").apply(lambda x: pd.Series({"n": len(x),
        "rho": stats.spearmanr(x.r60, x.un)[0] if len(x) > 4 else np.nan}))
    out["rho_by_coin"] = g.groupby("coin").apply(lambda x: pd.Series({"n": len(x),
        "rho": stats.spearmanr(x.r60, x.un)[0] if len(x) > 4 else np.nan}))
    # linear slope un on r60
    lr = stats.linregress(g.r60, g.un)
    out["ols_H5"] = pd.Series({"slope": lr.slope, "t": lr.slope / lr.stderr, "n": len(g)})
    # pierce days (all bars) in fa, by r60 half
    p = fa[(fa.H == 5) & fa.pierce]
    out["pierce_all"] = pd.Series({"n": len(p), "days": p.day.nunique(), "un": p.un.mean(),
        "rho_r60": stats.spearmanr(p.r60, p.un)[0] if len(p) > 4 else np.nan,
        "un_shallow": p[p.r60 > p.r60.median()].un.mean(), "un_deep": p[p.r60 <= p.r60.median()].un.mean()})
    # outside fa: is it the same? (other regimes, H5 off0)
    o = df[(~df.fa) & (df.H == 5) & (df.off == 0)]
    out["rho_nonfa"] = pd.Series({"n": len(o), "rho": stats.spearmanr(o.r60, o.un)[0], "p": stats.spearmanr(o.r60, o.un)[1]})
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 5, 10]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            rs = np.array(rs)
            drift[(coin, h)] = rs.mean() if len(rs) else np.nan
            usual[(coin, h)] = rs.std(ddof=1) if len(rs) > 1 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            rng = (df["high"] - df["low"]).rolling(30, min_periods=30).mean().values
            mv = np.r_[np.nan, np.diff(c)] / rng
            ret1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            ts = pd.to_datetime(df["timestamp"])
            inreg = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            for h in H:
                for i in range(0, len(c) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=ts.iloc[i].date(), year=ts.iloc[i].year,
                                     reg=inreg[i], mv=mv[i], r1=ret1[i],
                                     fwd=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     tot=c[i + h] / c[i] - 1, usual=usual[(coin, h)]))
    d = pd.DataFrame(rows).dropna(subset=["mv"])

    def ct(g):
        s = g.groupby("day")["fwd"].sum()
        n = len(g); m = g["fwd"].mean()
        dev = g.assign(dv=g["fwd"] - m).groupby("day")["dv"].sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / n
        return pd.Series(dict(n=n, days=G, mean_pct=100 * m, t=m / se if se > 0 else np.nan,
                              tot_pct=100 * g["tot"].mean()))

    out = {}
    r = d[d.reg].copy()
    r["bin"] = pd.cut(r["mv"], [-np.inf, -1.5, -0.75, -0.25, 0, 0.25, 0.75, 1.5, np.inf])
    out["inreg_by_bin_h"] = r.groupby(["h", "bin"], observed=True).apply(ct).round(3)
    o = d[~d.reg].copy()
    o["bin"] = pd.cut(o["mv"], [-np.inf, -1.5, -0.75, -0.25, 0, 0.25, 0.75, 1.5, np.inf])
    out["outreg_by_bin_h3"] = o[o.h == 3].groupby("bin", observed=True).apply(ct).round(3)
    dn = r[(r.mv < 0)]
    out["inreg_down_by_coin_h3"] = dn[dn.h == 3].groupby("coin").apply(ct).round(3)
    out["inreg_down_by_year_h3"] = dn[dn.h == 3].groupby("year").apply(ct).round(3)
    out["inreg_all_by_h"] = r.groupby("h").apply(ct).round(3)
    sl = []
    for h in H:
        g = r[r.h == h]
        res = stats.linregress(g["mv"], g["fwd"])
        gd = g[g.mv < 0]
        res2 = stats.linregress(-gd["mv"], gd["fwd"])
        gu = g[g.mv > 0]
        res3 = stats.linregress(gu["mv"], gu["fwd"])
        sl.append(dict(h=h, slope_all=res.slope, t_all=res.slope / res.stderr,
                       slope_downsize=res2.slope, t_down=res2.slope / res2.stderr,
                       slope_upsize=res3.slope, t_up=res3.slope / res3.stderr))
    out["slopes_inreg"] = pd.DataFrame(sl).round(4)
    out["regime_share_cases_by_coin"] = d[d.h == 1].groupby("coin")["reg"].mean().round(3)
    return out

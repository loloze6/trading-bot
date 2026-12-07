def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allg = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            c = b["close"].values; h = b["high"].values; l = b["low"].values; o = b["open"].values
            fwd = np.full(n, np.nan)
            fwd[:n-H] = c[H:] / c[:n-H] - 1
            low30 = pd.Series(l).shift(1).rolling(30).min().values
            r1 = pd.Series(c).pct_change().values
            r5 = pd.Series(c).pct_change(5).values
            r20 = pd.Series(c).pct_change(20).values
            r60 = pd.Series(c).pct_change(60).values
            rng = (h - l) / c
            rng20 = pd.Series(rng).shift(1).rolling(20).mean().values
            clv = np.where(h > l, (c - l) / (h - l), np.nan)
            vol = b["volume"].values
            vrel = vol / pd.Series(vol).shift(1).rolling(20).mean().values
            pierce = (l < low30) & (c >= low30)
            depth = np.where(pierce, (low30 - l) / low30, 0.0)
            ts = pd.to_datetime(b["timestamp"])
            dist_low30 = c / low30 - 1
            # down-day streak
            dn = (pd.Series(r1) < 0).astype(int)
            streak = dn.groupby((dn != dn.shift()).cumsum()).cumsum().where(dn == 1, 0).values
            for i in range(0, n - H, H):
                allg.append(fwd[i])
                rows.append(dict(coin=coin, w=w, day=ts.iloc[i].normalize(), fwd=fwd[i],
                                 fa=(b["regime_trend"].iloc[i] == "falling") and (b["regime_agitation"].iloc[i] == "agitated"),
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 pierce=pierce[i], depth=depth[i], r1=r1[i], r5=r5[i], r20=r20[i], r60=r60[i],
                                 rngrel=rng[i] / rng20[i] if rng20[i] > 0 else np.nan, clv=clv[i], vrel=vrel[i],
                                 dlow=dist_low30[i], streak=streak[i], wd=ts.iloc[i].dayofweek,
                                 year=ts.iloc[i].year, fc=b["forecast"].iloc[i]))
        drift[coin] = np.nanmean(allg)
    df = pd.DataFrame(rows).dropna(subset=["fwd"])
    df["un"] = df["fwd"] - df["coin"].map(drift)
    fa = df[df.fa].copy()

    def tclust(s, days):
        g = pd.DataFrame({"v": s.values, "d": days.values}).groupby("d")["v"].sum()
        G = len(g)
        if G < 3: return np.nan
        m = s.mean(); n = len(s)
        dev = pd.DataFrame({"v": s.values - m, "d": days.values}).groupby("d")["v"].sum()
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / n
        return m / se

    def summ(g):
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_un": g["un"].mean(),
                          "t": tclust(g["un"], g["day"]), "hit": (g["fwd"] > 0).mean()})

    out = {}
    out["regime_all_grid"] = df.groupby(["trend", "agit"]).apply(summ)
    out["fa_pierce"] = fa.groupby("pierce").apply(summ)
    for f in ["r1", "r5", "r20", "r60", "rngrel", "clv", "vrel", "dlow", "streak"]:
        sub = fa.dropna(subset=[f]).copy()
        if len(sub) < 25: continue
        sub["q"] = pd.qcut(sub[f].rank(method="first"), 5, labels=False)
        tab = sub.groupby("q").apply(summ)
        tab["fmean"] = sub.groupby("q")[f].mean()
        rho, p = stats.spearmanr(sub[f], sub["un"])
        tab["rho"] = rho; tab["p"] = p
        out["fa_q_" + f] = tab
    out["fa_weekday"] = fa.groupby("wd").apply(summ)
    out["fa_year"] = fa.groupby("year").apply(summ)
    out["fa_coin"] = fa.groupby("coin").apply(summ)
    # book on regime days
    bk = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy(); b["ts"] = pd.to_datetime(b["timestamp"])
            v = b["postRebalance_total_value"].values
            r = pd.Series(v).pct_change().shift(-1).values
            fwdc = pd.Series(b["close"].values).pct_change().shift(-1).values
            m = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            bk.append(pd.DataFrame({"coin": coin, "r": r, "hold": fwdc, "pos": b["postRebalance_current_allocation"].values,
                                    "fa": m.values}))
    bk = pd.concat(bk).dropna()
    bkf = bk[bk.fa]
    out["book_fa"] = pd.Series({"n": len(bkf), "inpos": (bkf.pos.abs() > 0).mean(), "book_mean": bkf.r.mean(),
                                "hold_mean": bkf.hold.mean(),
                                "mean_hold_when_pos": bkf[bkf.pos > 0].hold.mean(),
                                "n_pos": (bkf.pos > 0).sum()})
    return out

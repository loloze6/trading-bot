def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for h in (5, 10, 20):
        for coin, ws in bars.items():
            # coin drift over all windows, non-overlapping grid
            fr_all = []
            per = []
            for w, df in ws.items():
                df = df.reset_index(drop=True)
                c = df["close"].values
                n = len(c)
                past20 = pd.Series(c).pct_change(20).values
                past5 = pd.Series(c).pct_change(5).values
                lr = np.log(pd.Series(c)).diff()
                vol20 = lr.rolling(20).std().values
                for i in range(0, n - h, h):
                    fr = c[i + h] / c[i] - 1
                    fr_all.append(fr)
                    per.append((w, i, fr, past20[i], past5[i], vol20[i],
                                df["regime_trend"].iat[i], df["regime_agitation"].iat[i],
                                pd.Timestamp(df["timestamp"].iat[i]).dayofweek))
            if not fr_all:
                continue
            drift = np.mean(fr_all); sd = np.std(fr_all, ddof=1)
            for (w, i, fr, p20, p5, v, tr, ag, dow) in per:
                rows.append(dict(h=h, coin=coin, w=w, fr=fr, ex=fr - drift, sx=(fr - drift) / sd,
                                 p20=p20, p5=p5, vol=v, reg=f"{tr} {ag}", tr=tr, ag=ag, dow=dow))
    R = pd.DataFrame(rows)
    def summ(g):
        n = len(g); m = g["ex"].mean(); s = g["ex"].std(ddof=1)
        return pd.Series({"n": n, "mean_ex": m, "t": m / (s / np.sqrt(n)) if n > 2 and s > 0 else np.nan,
                          "mean_sx": g["sx"].mean()})
    R = R.dropna(subset=["p20"])
    # slope of fwd excess (std units) on past 20d return standardized by coin, per regime and h
    sl = []
    for (h, reg), g in R.groupby(["h", "reg"]):
        g = g.dropna(subset=["p20", "vol"])
        if len(g) < 20: continue
        x = g["p20"] / (g["vol"] * np.sqrt(20))
        r = stats.spearmanr(x, g["sx"])
        lr_ = stats.linregress(x, g["sx"])
        sl.append(dict(h=h, reg=reg, n=len(g), rho=r.correlation, p=r.pvalue, slope=lr_.slope, t_slope=lr_.slope / lr_.stderr))
    out["slope_past20z_vs_fwd_by_regime"] = pd.DataFrame(sl)
    # quintiles of p20 in falling regimes, h=20 and h=10
    for h in (10, 20):
        g = R[(R.h == h)].copy()
        g["q"] = g.groupby("tr")["p20"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
        out[f"h{h}_trend_x_p20quartile"] = g.groupby(["tr", "q"]).apply(summ)
    # by regime overall h=20,10
    for h in (5, 20):
        out[f"h{h}_by_regime"] = R[R.h == h].groupby("reg").apply(summ)
    # past 5-day in falling agitated at h=5
    g = R[(R.h == 5)].copy()
    g["q5"] = g.groupby("reg")["p5"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["h5_reg_x_p5tercile"] = g.groupby(["reg", "q5"]).apply(summ)
    return out

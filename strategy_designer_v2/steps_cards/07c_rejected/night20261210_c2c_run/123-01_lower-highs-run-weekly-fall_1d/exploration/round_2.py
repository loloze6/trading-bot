def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            hi = df["high"].values.astype(float); cl = df["close"].values.astype(float); lo = df["low"].values.astype(float)
            n = len(df)
            lh = np.r_[0, (hi[1:] < hi[:-1]).astype(float)]
            cnt10 = pd.Series(lh).rolling(10, min_periods=10).sum().values
            # swing highs: local max over +/-2 days, known 2 days later
            sw = np.full(n, np.nan)
            for i in range(2, n - 2):
                if hi[i] == hi[i-2:i+3].max():
                    sw[i] = hi[i]
            # count of successive lower swing highs confirmed by bar t (peak at <= t-2)
            swrun = np.full(n, np.nan)
            for t in range(n):
                peaks = [sw[j] for j in range(max(0, t - 40), t - 1) if not np.isnan(sw[j])]
                k = 0
                for a, b in zip(peaks[::-1][:-1], peaks[::-1][1:]):
                    if a < b: k += 1
                    else: break
                swrun[t] = k
            s = pd.Series(hi)
            m5 = s.rolling(5).max().values
            step = m5 / np.r_[np.full(5, np.nan), m5[:-5]] - 1  # last 5-day peak vs previous 5-day peak
            ret20 = np.r_[np.full(20, np.nan), cl[20:] / cl[:-20] - 1]
            dret = np.r_[np.nan, cl[1:] / cl[:-1] - 1]
            vol20 = pd.Series(dret).rolling(20).std().values
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            for h in (3, 5, 7, 10, 14):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, fa=fa[i], cnt10=cnt10[i], swrun=swrun[i],
                                     step=step[i] / vol20[i] if vol20[i] > 0 else np.nan,
                                     ret20=ret20[i], r=cl[i+h] / cl[i] - 1, year=yr[i]))
    R = pd.DataFrame(rows)
    R["mu"] = R.groupby(["coin", "h"])["r"].transform("mean")
    R["ex"] = R["r"] - R["mu"]
    F = R[R.fa].copy()
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g.ex.mean(),
                              t=g.ex.mean() / (g.ex.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan))
    cr = {}
    for h in (3, 5, 7, 10, 14):
        g = F[F.h == h]
        for v in ["cnt10", "swrun", "step", "ret20"]:
            gg = g[[v, "ex"]].dropna()
            if len(gg) > 5:
                sl = stats.linregress(gg[v], gg["ex"])
                cr[f"h{h}_{v}"] = (len(gg), sl.slope, sl.slope / sl.stderr)
    out["slopes"] = pd.DataFrame(cr, index=["n", "slope", "t"]).T.round(4)
    for v in ["cnt10", "swrun", "step"]:
        g = F[F.h.isin([5, 7, 10])].copy()
        g = g.dropna(subset=[v])
        g["q"] = pd.qcut(g[v].rank(method="first"), 3, labels=["low", "mid", "high"])
        out[f"h5_7_10_{v}_terciles"] = g.groupby(["h", "q"]).apply(summ).round(4)
    g7 = F[F.h == 7].dropna(subset=["cnt10"])
    out["h7_cnt10_by_coin"] = g7.assign(many=g7.cnt10 >= 6).groupby(["coin", "many"]).apply(summ).round(4)
    out["h7_fa_by_year"] = F[F.h == 7].groupby("year").apply(summ).round(4)
    return out

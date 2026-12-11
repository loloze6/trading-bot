def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [1, 2, 3, 5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        # drift per h on non-overlapping grid, all windows
        drift = {}
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r1 = pd.Series(c).pct_change().values
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            year = pd.to_datetime(b["timestamp"]).dt.year.values
            # 20-day return as situation context
            r20 = pd.Series(c).pct_change(20).values
            for h in H:
                for i in range(0, len(c) - h, h):
                    if not fa[i] or np.isnan(r1[i]):
                        continue
                    f = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, year=year[i], h=h, r1=r1[i], r20=r20[i],
                                     fwd=f, unus=f - drift[h]))
    df = pd.DataFrame(rows)
    df["r1bin"] = pd.qcut(df["r1"], 5, labels=["q1 big fall", "q2", "q3", "q4", "q5 big rise"]) if len(df) else None

    def summ(g):
        n = len(g)
        m = g["unus"].mean()
        t = m / (g["unus"].std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series(dict(n=n, mean_unus_pct=100 * m, t=t, mean_fwd_pct=100 * g["fwd"].mean(),
                              mean_r1_pct=100 * g["r1"].mean()))
    out["by_h_r1bin"] = df.groupby(["h", "r1bin"], observed=True).apply(summ)
    # slope of fwd on r1 by h
    sl = []
    for h in H:
        g = df[df.h == h]
        res = stats.linregress(g["r1"], g["unus"])
        sl.append(dict(h=h, n=len(g), slope=res.slope, t=res.slope / res.stderr, corr=res.rvalue))
    out["slope_unus_on_r1"] = pd.DataFrame(sl)
    # up days only, by coin, h=1 and 3
    up = df[df.r1 > 0]
    out["up_by_coin_h"] = up[up.h.isin([1, 3])].groupby(["h", "coin"]).apply(summ)
    out["up_by_year_h3"] = up[up.h == 3].groupby("year").apply(summ)
    dn = df[df.r1 < 0]
    out["down_by_coin_h"] = dn[dn.h.isin([1, 3])].groupby(["h", "coin"]).apply(summ)
    # all regime days: drift
    out["all_regime_by_h"] = df.groupby("h").apply(summ)
    # 20-day return context, h=3
    g3 = df[df.h == 3].copy()
    g3["r20bin"] = pd.qcut(g3["r20"], 4, labels=["deep fall", "fall", "mild", "bounce"])
    out["h3_by_r20bin"] = g3.groupby("r20bin", observed=True).apply(summ)
    return out

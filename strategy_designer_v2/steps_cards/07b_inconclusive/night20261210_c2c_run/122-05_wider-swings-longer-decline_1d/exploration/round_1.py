def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H = [1, 3, 7, 14]
    rows = []
    drift = {}
    usual = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            r = pd.Series(c).pct_change()
            vol20 = r.rolling(20).std().values
            vol60m = r.rolling(20).std().rolling(60, min_periods=20).mean().values
            n = len(df)
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            r20 = np.full(n, np.nan)
            r20[20:] = c[20:] / c[:-20] - 1
            r1past = np.r_[np.nan, c[1:] / c[:-1] - 1]
            for h in H:
                for i in range(0, n - h, h):
                    if not fa[i]:
                        continue
                    rows.append(dict(coin=coin, w=w, year=yr[i], h=h,
                                     f=abs(df["forecast"].iloc[i]),
                                     vol=vol20[i], volrel=vol20[i] / vol60m[i] if vol60m[i] else np.nan,
                                     r20=r20[i], r1=r1past[i],
                                     ex=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     tot=c[i + h] / c[i] - 1,
                                     st=(c[i + h] / c[i] - 1 - drift[(coin, h)]) / usual[(coin, h)]))
    d = pd.DataFrame(rows)

    def reg(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 8 or g[x].std() == 0:
            return pd.Series(dict(n=len(g)))
        s = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr,
                              mean_ex=g["ex"].mean(), t_mean=stats.ttest_1samp(g["ex"], 0).statistic,
                              mean_tot=g["tot"].mean(), mean_st=g["st"].mean()))
    out["by_h_forecast"] = d.groupby("h").apply(lambda g: reg(g, "f"))
    out["by_h_rawvol"] = d.groupby("h").apply(lambda g: reg(g, "vol"))
    out["by_h_volrel"] = d.groupby("h").apply(lambda g: reg(g, "volrel"))
    d7 = d[d.h == 7]
    out["h7_by_coin"] = d7.groupby("coin").apply(lambda g: reg(g, "f"))
    out["h7_by_year"] = d7.groupby("year").apply(lambda g: reg(g, "f"))
    d7 = d7.copy()
    d7["fq"] = pd.qcut(d7["f"].rank(method="first"), 4, labels=False)
    out["h7_by_fquart"] = d7.groupby("fq").agg(n=("ex", "size"), f=("f", "mean"), ex=("ex", "mean"),
                                               tot=("tot", "mean"), st=("st", "mean"))
    d7["r20q"] = pd.qcut(d7["r20"].rank(method="first"), 4, labels=False)
    out["h7_by_r20quart"] = d7.groupby("r20q").agg(n=("ex", "size"), r20=("r20", "mean"), ex=("ex", "mean"),
                                                   tot=("tot", "mean"), st=("st", "mean"))
    d7["r1s"] = np.sign(d7["r1"])
    out["h7_by_lastday_sign"] = d7.groupby("r1s").agg(n=("ex", "size"), ex=("ex", "mean"), tot=("tot", "mean"))
    out["h7_reg_r20"] = reg(d7, "r20")
    return out

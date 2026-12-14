def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for H in (5, 10, 20):
        for coin, wins in bars.items():
            rets = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    rets.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(rets) if rets else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; v = df["volume"].values.astype(float)
            n = len(c)
            vs = pd.Series(v)
            v5 = vs.rolling(5).mean()
            v30 = vs.shift(5).rolling(30).mean()
            vr = np.log(v5 / v30).values
            r5 = pd.Series(c).pct_change(5).values
            r20 = pd.Series(c).pct_change(20).values
            for i in range(0, n, 5):
                rec = dict(coin=coin, w=w, trend=df["regime_trend"].iat[i],
                           agit=df["regime_agitation"].iat[i], vr=vr[i], r5=r5[i], r20=r20[i],
                           fc=df["forecast"].iat[i], year=pd.Timestamp(df["timestamp"].iat[i]).year)
                for H in (5, 10, 20):
                    rec[f"x{H}"] = (c[i + H] / c[i] - 1 - drift[(coin, H)]) if i + H < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    def summ(g, col="x5"):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    ris = d[(d.trend == "rising")]
    sit = ris[ris.r5 > 0].dropna(subset=["vr"])
    out["rising_by_r5sign"] = ris.dropna(subset=["r5"]).groupby(ris.r5 > 0).apply(summ)
    sit = sit.assign(vq=pd.qcut(sit.vr, 5, labels=False), rq=pd.qcut(sit.r5, 5, labels=False))
    for H in (5, 10, 20):
        out[f"sit_by_volq_x{H}"] = sit.groupby("vq").apply(lambda g: summ(g, f"x{H}"))
    out["sit_by_r5q_x5"] = sit.groupby("rq").apply(summ)
    out["sit_by_r5q_x10"] = sit.groupby("rq").apply(lambda g: summ(g, "x10"))
    out["sit_by_coin"] = sit.groupby("coin").apply(summ)
    out["sit_by_agit"] = sit.groupby("agit").apply(summ)
    out["sit_by_year"] = sit.groupby("year").apply(summ)
    # volume grading in all rising bars (any r5)
    r = ris.dropna(subset=["vr", "x5"])
    out["rising_all_vr_corr"] = pd.Series({k: stats.pearsonr(r.vr, r[k].fillna(0))[0] for k in ["x5"]})
    s2 = sit.dropna(subset=["x5"])
    out["sit_slope_vr"] = pd.Series(dict(zip(["slope", "t"], [stats.linregress(s2.vr, s2.x5).slope, stats.linregress(s2.vr, s2.x5).slope / stats.linregress(s2.vr, s2.x5).stderr])))
    out["sit_slope_r5"] = pd.Series({"slope": stats.linregress(s2.r5, s2.x5).slope, "t": stats.linregress(s2.r5, s2.x5).slope / stats.linregress(s2.r5, s2.x5).stderr})
    s3 = sit.dropna(subset=["x5", "r20"])
    lr = stats.linregress(s3.r20, s3.x5)
    out["sit_slope_r20"] = pd.Series({"slope": lr.slope, "t": lr.slope / lr.stderr, "n": len(s3)})
    out["by_vq_agit"] = sit.groupby(["agit", "vq"]).apply(summ)
    return out

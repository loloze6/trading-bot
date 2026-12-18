def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            f = df["funding_rate"].astype(float)
            sc = f.abs().rolling(60, min_periods=20).mean()
            mu = f.rolling(60, min_periods=20).mean()
            sd = f.rolling(60, min_periods=20).std()
            zd = (f - mu) / sd
            z = f / sc
            f3 = f.rolling(3, min_periods=3).mean()
            zd3 = (f3 - mu) / sd
            c = df["close"].astype(float).values
            fc = df["forecast"].astype(float)
            n = len(df)
            for h in (5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ts=df["timestamp"].iloc[i],
                                     z=z.iloc[i], zd=zd.iloc[i], zd3=zd3.iloc[i], f=f.iloc[i], fc=fc.iloc[i],
                                     r=c[i + h] / c[i] - 1,
                                     trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows)
    d["ex"] = d["r"] - d.groupby(["coin", "h"])["r"].transform("mean")
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")

    def tday(x, col="ex"):
        x = x.dropna(subset=[col])
        if len(x) < 3:
            return np.nan
        m = x[col].mean()
        s = x.groupby("day")[col].apply(lambda v: (v - m).sum())
        K = len(s)
        if K < 3:
            return np.nan
        se = np.sqrt((s ** 2).sum() * K / (K - 1)) / len(x)
        return m / se

    def summ(x):
        return pd.Series(dict(n=len(x), days=x["day"].nunique(), mean_ex=x["ex"].mean(), t=tday(x)))

    out = {}
    d5 = d[d.h == 5]
    out["forecast_pos_vs_funding_sign"] = pd.crosstab(d5.fc > 0, d5.f < 0)
    out["h5_fcpos_by_fsign"] = d5[d5.fc > 0].assign(fneg=d5.f < 0).groupby("fneg").apply(summ)
    for col in ["zd", "zd3"]:
        for h in (5, 10):
            x = d[(d.h == h)].dropna(subset=[col]).copy()
            x["b"] = pd.cut(x[col], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
            out[f"h{h}_{col}_bucket"] = x.groupby("b", observed=True).apply(summ)
    x = d5.dropna(subset=["zd"]).copy()
    x["b"] = np.where(x.zd > 1, "high", np.where(x.zd < -1, "low", "mid"))
    out["h5_zd_trend"] = x.groupby(["trend", "b"]).apply(summ)
    out["h5_zd_agit"] = x.groupby(["agit", "b"]).apply(summ)
    out["h5_zd_coin_high"] = x[x.b == "high"].groupby("coin").apply(summ)
    out["h5_zd_coin_low"] = x[x.b == "low"].groupby("coin").apply(summ)
    out["h5_zd_window"] = x.groupby(["w", "b"]).apply(lambda y: pd.Series(dict(n=len(y), mean_ex=y.ex.mean())))
    out["spearman_zd"] = d.dropna(subset=["zd"]).groupby("h").apply(lambda y: pd.Series(dict(rho=stats.spearmanr(y.zd, y.ex)[0], n=len(y))))
    return out

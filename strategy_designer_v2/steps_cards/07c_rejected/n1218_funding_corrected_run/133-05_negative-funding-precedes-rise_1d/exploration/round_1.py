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
            z = f / sc
            c = df["close"].astype(float).values
            n = len(df)
            for h in (1, 3, 5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=df["timestamp"].iloc[i],
                                     z=z.iloc[i], f=f.iloc[i], r=c[i + h] / c[i] - 1,
                                     trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                                     year=pd.to_datetime(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    d["ex"] = d["r"] - d.groupby(["coin", "h"])["r"].transform("mean")
    d = d.dropna(subset=["z"])
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")

    def tday(x):
        s = x.groupby("day")["ex"].apply(lambda v: (v - x["ex"].mean()).sum())
        K = len(s)
        if K < 3:
            return np.nan
        se = np.sqrt((s ** 2).sum() * K / (K - 1)) / len(x)
        return x["ex"].mean() / se

    # buckets of z per horizon
    d["zb"] = pd.cut(d["z"], [-np.inf, -2, -1, -0.3, 0, 0.3, 1, 2, np.inf])
    out = {}
    g = d.groupby(["h", "zb"], observed=True).apply(
        lambda x: pd.Series(dict(n=len(x), mean_ex=x["ex"].mean(), t=tday(x))))
    out["by_h_zbucket"] = g
    # correlation z vs ex per horizon
    cc = d.groupby("h").apply(lambda x: pd.Series(dict(
        spearman=stats.spearmanr(x["z"], x["ex"])[0], n=len(x),
        neg_mean=x.loc[x.z < 0, "ex"].mean(), pos_mean=x.loc[x.z > 0, "ex"].mean(),
        t_neg_minus_pos=stats.ttest_ind(x.loc[x.z < 0, "ex"], x.loc[x.z > 0, "ex"], equal_var=False)[0])))
    out["by_h_corr"] = cc
    d5 = d[d.h == 5]
    out["h5_neg_by_coin"] = d5[d5.z < 0].groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x.ex.mean(), share_neg=(x.f<0).mean())))
    out["h5_pos_by_coin"] = d5[d5.z > 1].groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x.ex.mean())))
    out["h5_by_trend_side"] = d5.assign(side=np.where(d5.z < -1, "neg", np.where(d5.z > 1, "highpos", "mid"))).groupby(["trend", "side"]).apply(
        lambda x: pd.Series(dict(n=len(x), mean_ex=x.ex.mean(), t=tday(x))))
    out["h5_by_agit_side"] = d5.assign(side=np.where(d5.z < -1, "neg", np.where(d5.z > 1, "highpos", "mid"))).groupby(["agit", "side"]).apply(
        lambda x: pd.Series(dict(n=len(x), mean_ex=x.ex.mean(), t=tday(x))))
    out["h5_by_year_side"] = d5.assign(side=np.where(d5.z < -1, "neg", np.where(d5.z > 1, "highpos", "mid"))).groupby(["year", "side"]).apply(
        lambda x: pd.Series(dict(n=len(x), mean_ex=x.ex.mean())))
    out["share_funding_negative"] = float((d5.f < 0).mean())
    return out

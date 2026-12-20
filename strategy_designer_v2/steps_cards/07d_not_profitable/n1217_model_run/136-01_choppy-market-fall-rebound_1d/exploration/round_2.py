def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            s20 = r1.rolling(20).std()
            z = (-r1).clip(lower=0) / s20
            fwd2 = c.shift(-2) / c - 1
            fwd4 = c.shift(-4) / c - 1
            alloc = b["postRebalance_current_allocation"].astype(float)
            for i in range(0, len(b), 2):
                rows.append(dict(coin=coin, w=w, pos=i, trend=b["regime_trend"].iat[i],
                                 agit=b["regime_agitation"].iat[i], z=z.iat[i],
                                 fwd2=fwd2.iat[i], fwd4=fwd4.iat[i] if i % 4 == 0 else np.nan,
                                 alloc=alloc.iat[i], day=str(b["timestamp"].iat[i])[:10]))
    g = pd.DataFrame(rows).dropna(subset=["fwd2", "z"])
    d2 = g.groupby("coin")["fwd2"].mean(); d4 = g.groupby("coin")["fwd4"].mean()
    g["ex2"] = g["fwd2"] - g["coin"].map(d2); g["ex4"] = g["fwd4"] - g["coin"].map(d4)
    ch = g[g.trend == "choppy"].copy()
    ch["zb"] = pd.cut(ch["z"], [-0.01, 0.0001, 1, 10], labels=["up", "0-1", ">1"])

    def tday(df, col):
        x = df.dropna(subset=[col])
        s = x.groupby("day")[col].sum()
        n = len(x); m = x[col].mean()
        se = np.sqrt((s ** 2).sum()) / n if n > 1 else np.nan
        return pd.Series(dict(n=n, days=x.day.nunique(), mean=m, t_day=m / se if se else np.nan))
    out = {}
    out["choppy zb ex2"] = ch.groupby("zb", observed=True).apply(lambda d: tday(d, "ex2"))
    out["choppy zb ex4"] = ch.groupby("zb", observed=True).apply(lambda d: tday(d, "ex4"))
    out["choppy zb mean alloc"] = ch.groupby("zb", observed=True)["alloc"].agg(["mean", lambda s: (s.abs() > 1e-6).mean()])
    ch["ag"] = np.where(ch.agit == "agitated", "agitated", "not")
    out["choppy ag x zb ex2"] = ch.groupby(["ag", "zb"], observed=True).apply(lambda d: tday(d, "ex2"))
    big = ch[ch.z > 1].copy()
    big["wg"] = big["w"].str[1:].astype(int).apply(lambda k: "w1-6" if k <= 6 else ("w7-12" if k <= 12 else "w13-18"))
    out["z>1 by window group"] = big.groupby("wg").apply(lambda d: tday(d, "ex2"))
    out["z>1 total move vs cost"] = pd.Series(dict(mean_fwd2=big.fwd2.mean(), cost=0.0028, n=len(big)))
    # graded within z>0: slope with z^2 vs z
    pos = ch[ch.z > 0]
    out["slope corr z / z^2"] = pd.Series(dict(corr_z=pos[["z", "ex2"]].corr().iloc[0, 1],
                                               corr_z2=np.corrcoef(pos.z ** 2, pos.ex2)[0, 1],
                                               corr_excess_z=np.corrcoef((pos.z - 1).clip(lower=0), pos.ex2)[0, 1]))
    return out

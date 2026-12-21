def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; days = data["days"]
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
            for i in range(0, len(b), 2):
                rows.append(dict(coin=coin, w=w, pos=i, trend=b["regime_trend"].iat[i],
                                 agit=b["regime_agitation"].iat[i], z=z.iat[i], r1=r1.iat[i],
                                 fwd2=fwd2.iat[i], fwd4=fwd4.iat[i] if i % 4 == 0 else np.nan,
                                 fc=b["forecast"].iat[i], day=str(b["timestamp"].iat[i])[:10]))
    g = pd.DataFrame(rows).dropna(subset=["fwd2", "z"])
    drift = g.groupby("coin")["fwd2"].mean()
    g["ex2"] = g["fwd2"] - g["coin"].map(drift)
    ch = g[g.trend == "choppy"].copy()
    ch["zb"] = pd.cut(ch["z"], [-0.01, 0.0001, 0.5, 1, 1.5, 2, 10], labels=["up", "0-.5", ".5-1", "1-1.5", "1.5-2", ">2"])

    def summ(df):
        n = len(df)
        return pd.Series(dict(n=n, mean_fwd2=df["fwd2"].mean(), mean_ex2=df["ex2"].mean(),
                              t_ex=df["ex2"].mean() / (df["ex2"].std() / np.sqrt(n)) if n > 2 else np.nan))
    out = {}
    out["choppy by fall bucket"] = ch.groupby("zb", observed=True).apply(summ)
    out["choppy by agit x bucket"] = ch.groupby(["agit", "zb"], observed=True).apply(summ)
    nc = g[g.trend != "choppy"].copy()
    nc["zb"] = pd.cut(nc["z"], [-0.01, 0.0001, 0.5, 1, 1.5, 2, 10], labels=["up", "0-.5", ".5-1", "1-1.5", "1.5-2", ">2"])
    out["non-choppy by trend x bucket"] = nc.groupby(["trend", "zb"], observed=True).apply(summ)
    # book on choppy days vs holding, by agitation
    br = []
    for coin, ws in days.items():
        for w, d in ws.items():
            b = bars[coin][w]
            b2 = b.copy(); b2["day"] = b2["timestamp"].astype(str).str[:10]
            last = b2.groupby("day").last()[["regime_trend", "regime_agitation", "postRebalance_current_allocation"]]
            d = d.copy(); d["day"] = d["day"].astype(str).str[:10]
            d = d.set_index("day").join(last)
            d["prev_trend"] = d["regime_trend"].shift(1); d["prev_agit"] = d["regime_agitation"].shift(1)
            d["prev_alloc"] = d["postRebalance_current_allocation"].shift(1)
            d["coin"] = coin; d["w"] = w
            br.append(d)
    B = pd.concat(br).dropna(subset=["book_return", "coin_return"])
    Bc = B[B.prev_trend == "choppy"]
    def sh(x): return x.mean() / x.std() * np.sqrt(365)
    res = {}
    for a, sub in Bc.groupby("prev_agit"):
        res[a] = dict(n=len(sub), book_mean=sub.book_return.mean(), hold_mean=sub.coin_return.mean(),
                      book_sh=sh(sub.book_return), hold_sh=sh(sub.coin_return), mean_alloc=sub.prev_alloc.mean())
    out["book choppy by agit"] = pd.DataFrame(res).T
    Bc2 = Bc.copy(); Bc2["inpos"] = Bc2.prev_alloc.abs() > 1e-6
    out["book in/out position"] = Bc2.groupby("inpos").agg(n=("coin_return", "size"), coin_mean=("coin_return", "mean"), book_mean=("book_return", "mean"))
    out["alloc corr with fall z"] = float(ch[["z", "fc"]].corr().iloc[0, 1])
    tr = data["trades"]
    T = pd.concat([t for ws in tr.values() for t in ws.values()])
    out["trades"] = pd.Series(dict(n=len(T), mean_pl=T.profit_loss_percent.mean(), mean_net=T.net_profit_loss_percent.mean(),
                                   mean_days=T.duration_minutes.mean() / 1440))
    return out

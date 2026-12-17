def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(c)
            r1 = np.r_[np.nan, c[1:]/c[:-1]-1]
            for h in (5, 20):
                for i in range(0, n-h, h):
                    prev5 = c[i]/c[i-5]-1 if i >= 5 else np.nan
                    prev20 = c[i]/c[i-20]-1 if i >= 20 else np.nan
                    vol10 = np.nanstd(r1[max(1,i-9):i+1]) if i >= 10 else np.nan
                    hi = df["high"].values[max(0,i-19):i+1].max(); lo = df["low"].values[max(0,i-19):i+1].min()
                    pos = (c[i]-lo)/(hi-lo) if hi > lo else np.nan
                    bl = df.get("debug_info.components.broken_low.last_history_value")
                    blv = bl.iloc[i] if bl is not None else np.nan
                    rows.append(dict(coin=coin, w=w, h=h, ret=c[i+h]/c[i]-1, r1=r1[i], prev5=prev5, prev20=prev20,
                                     vol10=vol10, pos=pos, trend=df["regime_trend"].iloc[i],
                                     agit=df["regime_agitation"].iloc[i], alloc=df["postRebalance_current_allocation"].iloc[i],
                                     bl=blv, wd=pd.Timestamp(df["timestamp"].iloc[i]).dayofweek,
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    R = pd.DataFrame(rows)
    def summ(g):
        x = g["ret"].dropna()
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>2 else np.nan))
    for h in (5, 20):
        S = R[R.h == h].copy()
        drift = S.groupby("coin")["ret"].transform("mean")
        S["ex"] = S["ret"] - drift
        def summ2(g):
            x = g["ex"].dropna()
            return pd.Series(dict(n=len(x), mean_ex=x.mean(), t=x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>2 else np.nan))
        out[f"h{h} by regime"] = S.groupby(["trend","agit"]).apply(summ2)
        for col in ["r1","prev5","prev20","vol10","pos"]:
            S[col+"_q"] = pd.qcut(S[col], 5, labels=False, duplicates="drop")
            out[f"h{h} by {col} quintile"] = S.groupby(col+"_q").apply(summ2)
        out[f"h{h} by weekday"] = S.groupby("wd").apply(summ2)
        C = S[S.agit=="calm"]
        C2 = C.copy(); C2["p20q"] = pd.qcut(C2["prev20"], 5, labels=False, duplicates="drop")
        out[f"h{h} calm by prev20 q"] = C2.groupby("p20q").apply(summ2)
        out[f"h{h} short-held vs not (calm)"] = C.assign(held=C.alloc<0).groupby("held").apply(summ2)
        Bk = C[C.bl.notna()].copy()
        if len(Bk) > 10:
            Bk["blq"] = pd.qcut(Bk["bl"], 3, labels=False, duplicates="drop")
            out[f"h{h} broken-low raw tercile"] = Bk.groupby("blq").apply(summ2)
    # book daily by regime
    d = []
    for coin, wins in data["days"].items():
        for w, df in wins.items():
            b = bars[coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()[["regime_trend","regime_agitation"]].shift(1)
            df = df.copy(); df["day"] = pd.to_datetime(df["day"]).dt.floor("D")
            df = df.merge(last, left_on="day", right_index=True, how="left")
            df["coin"] = coin
            d.append(df)
    D = pd.concat(d)
    out["book daily by prev regime"] = D.groupby(["regime_trend","regime_agitation"]).agg(
        n=("book_return","count"), book_bps=("book_return", lambda x: x.mean()*1e4), coin_bps=("coin_return", lambda x: x.mean()*1e4))
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values() if len(t)])
    out["trades by coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count","mean","median"])
    out["trades n"] = len(T)
    return out

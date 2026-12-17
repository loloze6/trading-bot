def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = 10
    rows = []
    daily = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            r1 = pd.Series(c).pct_change().values
            ret20 = pd.Series(c).pct_change(20).values
            # evenness: share of 20d losses not in 3 largest
            losses = pd.Series(np.where(r1 < 0, -r1, 0.0))
            def ev(x):
                s = x.sum()
                if s <= 0: return np.nan
                return 1 - np.sort(x)[-3:].sum() / s
            even = losses.rolling(20).apply(ev, raw=True).values
            vol20 = pd.Series(r1).rolling(20).std().values
            vol90 = pd.Series(r1).rolling(90, min_periods=40).std().values
            ts = pd.to_datetime(df["timestamp"])
            reg = (df["regime_trend"].astype(str) + " " + df["regime_agitation"].astype(str)).values
            for i in range(0, n - H, H):
                rows.append(dict(coin=coin, w=w, reg=reg[i], ret20=ret20[i], even=even[i],
                                 r1=r1[i], vol20=vol20[i], vol90=vol90[i],
                                 fwd=c[i + H] / c[i] - 1, fwd5=c[min(i + 5, n - 1)] / c[i] - 1,
                                 fc=df["forecast"].iloc[i]))
            for i in range(1, n - 1):
                daily.append(dict(coin=coin, w=w, reg=reg[i], r1=r1[i], nxt=c[i + 1] / c[i] - 1,
                                  wd=ts.iloc[i].weekday(), vol20=vol20[i]))
    g = pd.DataFrame(rows)
    d = pd.DataFrame(daily)
    drift = g.groupby("coin")["fwd"].mean()
    g["ex"] = g["fwd"] - g["coin"].map(drift)
    out = {}
    out["cases by regime"] = g.groupby("reg")["ex"].agg(["count", "mean", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    def qtab(sub, col, q=4):
        sub = sub.dropna(subset=[col, "ex"])
        if len(sub) < 20: return pd.DataFrame()
        sub = sub.assign(qq=pd.qcut(sub[col], q, labels=False, duplicates="drop"))
        return sub.groupby("qq").agg(n=("ex", "size"), lo=(col, "min"), hi=(col, "max"),
                                     mean_ex=("ex", "mean"),
                                     t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    cc = g[g.reg == "choppy calm"]
    out["choppy calm: ex10 by ret20 quartile"] = qtab(cc, "ret20")
    out["choppy calm: ex10 by evenness quartile (falls only)"] = qtab(cc[cc.ret20 < 0], "even", 3)
    out["choppy agitated: ex10 by ret20 quartile"] = qtab(g[g.reg == "choppy agitated"], "ret20")
    out["falling calm: ex10 by ret20 quartile"] = qtab(g[g.reg == "falling calm"], "ret20")
    out["rising calm: ex10 by ret20 quartile"] = qtab(g[g.reg == "rising calm"], "ret20")
    out["falling agitated: ex10 by ret20 quartile"] = qtab(g[g.reg == "falling agitated"], "ret20")
    out["rising agitated: ex10 by ret20 quartile"] = qtab(g[g.reg == "rising agitated"], "ret20")
    # vol ratio
    g["vr"] = g["vol20"] / g["vol90"]
    out["all: ex10 by vol20/vol90 quartile"] = qtab(g, "vr")
    # large one-day moves, next-day return by regime
    d["z"] = d["r1"] / d["vol20"]
    dd = d.dropna(subset=["z"])
    dd = dd.assign(zb=pd.cut(dd["z"], [-np.inf, -2, -1, 1, 2, np.inf]))
    out["next day ret by z of today (all)"] = dd.groupby("zb")["nxt"].agg(["count", "mean", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    out["weekday next-day mean"] = d.groupby("wd")["nxt"].agg(["count", "mean", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    return out

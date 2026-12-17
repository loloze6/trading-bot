def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in (10, 20):
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            z = r1 / r1.rolling(20).std()
            r2 = c / c.shift(2) - 1
            mabs = r2.abs().rolling(20).mean()
            rec = r2 / mabs
            n = len(b)
            for t in range(2, n):
                if pd.notna(z.iloc[t - 2]) and z.iloc[t - 2] <= -2 and pd.notna(rec.iloc[t]):
                    d = dict(coin=coin, win=w, day=str(b["timestamp"].iloc[t])[:10],
                             reg=str(b["regime_trend"].iloc[t]) + " " + str(b["regime_agitation"].iloc[t]),
                             rec=rec.iloc[t], fz=z.iloc[t - 2], fc=b["forecast"].iloc[t],
                             alloc=b["postRebalance_current_allocation"].iloc[t],
                             yr=str(b["timestamp"].iloc[t])[:4])
                    for h in (10, 20):
                        d[f"s{h}"] = -(c.iloc[t + h] / c.iloc[t] - 1 - drift[h]) if t + h < n else np.nan
                    rows.append(d)
    df = pd.DataFrame(rows)
    df["recb"] = pd.cut(df["rec"], [-99, -1, 0, 1, 99], labels=["slide<-1", "-1..0", "0..1", "rebound>1"])

    def ct(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 3:
            return pd.Series(dict(n=len(s), days=0, mean=np.nan, t=np.nan))
        dev = s[col] - s[col].mean()
        g = dev.groupby(s["day"]).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / max(G - 1, 1)) / len(s)
        return pd.Series(dict(n=len(s), days=G, mean=s[col].mean(), t=s[col].mean() / se if se > 0 else np.nan))

    fc = df[df.reg == "falling calm"]
    out = {}
    out["fallcalm forecast by recb"] = fc.groupby("recb").agg(n=("fc", "size"), fc_mean=("fc", "mean"),
                                                             share_short=("fc", lambda x: (x < 0).mean()),
                                                             alloc_mean=("alloc", "mean"))
    out["fallcalm rec<0 s20"] = ct(fc[fc.rec < 0], "s20")
    out["fallcalm rec<0 s10"] = ct(fc[fc.rec < 0], "s10")
    out["fallcalm rec>=0 s20"] = ct(fc[fc.rec >= 0], "s20")
    out["fallcalm rec<0 by year s20"] = fc[fc.rec < 0].groupby("yr").apply(lambda s: ct(s, "s20"))
    out["fallcalm rec<0 by coin s20"] = fc[fc.rec < 0].groupby("coin").apply(lambda s: ct(s, "s20"))
    out["fallcalm rec<0 corr"] = fc[fc.rec < 0][["rec", "fz", "s10", "s20"]].corr().loc[["rec", "fz"], ["s10", "s20"]]
    out["fallcalm fall depth tercile s20"] = fc.assign(q=pd.qcut(fc.fz, 3, labels=["deep", "mid", "shallow"])).groupby("q").apply(lambda s: ct(s, "s20"))
    return out

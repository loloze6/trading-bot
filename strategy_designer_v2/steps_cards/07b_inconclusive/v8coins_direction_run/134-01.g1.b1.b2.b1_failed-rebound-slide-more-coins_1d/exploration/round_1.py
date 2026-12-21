def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        # drift per horizon from non-overlapping grid across windows
        drift = {}
        for h in (5, 10, 20):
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
                             trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                             rec=rec.iloc[t], fz=z.iloc[t - 2],
                             yr=str(b["timestamp"].iloc[t])[:4])
                    for h in (5, 10, 20):
                        d[f"s{h}"] = -(c.iloc[t + h] / c.iloc[t] - 1 - drift[h]) if t + h < n else np.nan
                    rows.append(d)
    df = pd.DataFrame(rows)
    df["reg"] = df["trend"] + " " + df["agit"]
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

    out = {}
    for h in (5, 10, 20):
        out[f"by regime s{h}"] = df.groupby("reg").apply(lambda s: ct(s, f"s{h}"))
    fc = df[df.reg == "falling calm"]
    for h in (5, 10, 20):
        out[f"fallcalm by rec s{h}"] = fc.groupby("recb").apply(lambda s: ct(s, f"s{h}"))
    fc2 = fc[fc.rec < 1]
    out["fallcalm rec<1 by coin s20"] = fc2.groupby("coin").apply(lambda s: ct(s, "s20"))
    out["fallcalm rec<1 by year s20"] = fc2.groupby("yr").apply(lambda s: ct(s, "s20"))
    out["fallcalm rec<1 corr rec vs s20"] = fc2[["rec", "s20", "s10", "s5"]].corr().iloc[0]
    out["falling(any agit) by rec s20"] = df[df.trend == "falling"].groupby("recb").apply(lambda s: ct(s, "s20"))
    out["all regimes by rec s20"] = df.groupby("recb").apply(lambda s: ct(s, "s20"))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5, 10, 20]
    rows = []
    drift = {}
    sd = {}
    for coin, wins in data["bars"].items():
        for h in H:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
            sd[(coin, h)] = np.std(allr, ddof=1) if len(allr) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            z = r / r.rolling(30, min_periods=20).std()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = (b["close"] - b["low"]) / rng
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in H:
                for start in range(0, n - h, h):
                    cell = range(start, min(start + h, n - h))
                    for i in cell:
                        if reg.iloc[i] and z.iloc[i] < 0 and not np.isnan(z.iloc[i]):
                            fr = c.iloc[i + h] / c.iloc[i] - 1
                            rows.append(dict(coin=coin, win=w, h=h, z=z.iloc[i], cl=cl.iloc[i],
                                             fr=fr, ex=-(fr - drift[(coin, h)]),
                                             tot=-fr, st=-(fr - drift[(coin, h)]) / sd[(coin, h)],
                                             yr=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                             day=str(b["timestamp"].iloc[i])[:10]))
                            break
    df = pd.DataFrame(rows)
    out = {}
    def tday(g):
        s = g.groupby("day")["ex"].sum()
        n = len(s)
        return s.mean() / (s.std(ddof=1) / np.sqrt(n)) * (n / len(g)) if n > 2 else np.nan
    # by horizon and z bucket
    df["zb"] = pd.cut(df["z"], [-99, -2, -1.25, -0.6, 0], labels=["<-2", "-2..-1.25", "-1.25..-0.6", "-0.6..0"])
    t = df.groupby(["h", "zb"]).agg(n=("ex", "size"), ex_mean=("ex", "mean"), tot_mean=("tot", "mean"), strength=("st", "mean"))
    out["short excess by horizon and fall size (pos=decline)"] = t.round(4)
    # slope per horizon
    sl = []
    for h, g in df.groupby("h"):
        res = stats.linregress(-g["z"], g["ex"])
        sl.append(dict(h=h, n=len(g), slope=res.slope, t=res.slope / res.stderr, mean_ex=g["ex"].mean(), t_mean_day=tday(g)))
    out["slope of excess on |z| by horizon"] = pd.DataFrame(sl).round(4)
    g5 = df[df.h == 5]
    big = g5[g5.z < -1.25]
    out["h5 big falls by coin"] = big.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean")).round(4)
    out["h5 big falls by year"] = big.groupby("yr").agg(n=("ex", "size"), ex=("ex", "mean")).round(4)
    g20 = df[(df.h == 20) & (df.z < -1.25)]
    out["h20 big falls by close location tercile"] = g20.groupby(pd.cut(g20["cl"], [-0.01, 0.33, 0.66, 1.01])).agg(n=("ex", "size"), ex=("ex", "mean")).round(4)
    out["h5 big falls by close location tercile"] = big.groupby(pd.cut(big["cl"], [-0.01, 0.33, 0.66, 1.01])).agg(n=("ex", "size"), ex=("ex", "mean")).round(4)
    return out

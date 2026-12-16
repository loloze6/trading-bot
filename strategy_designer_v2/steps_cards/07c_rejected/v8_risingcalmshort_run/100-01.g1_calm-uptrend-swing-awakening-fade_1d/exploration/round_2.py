import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    H = [5, 10, 20]
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r = c.pct_change()
            s60 = r.rolling(60, min_periods=20).std()
            s10 = r.rolling(10, min_periods=8).std()
            z1 = r / s60.shift(1)
            ret10 = c / c.shift(10) - 1
            z10 = ret10 / (s60 * np.sqrt(10))
            ret5 = c / c.shift(5) - 1
            z5 = ret5 / (s60 * np.sqrt(5))
            mn5 = (r / s60.shift(1)).rolling(5, min_periods=3).min()
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            dd = c / c.rolling(20, min_periods=5).max() - 1
            ddz = dd / (s60 * np.sqrt(20))
            for h in H:
                for i in np.arange(0, len(c) - h, h):
                    if not rc.iloc[i] or pd.isna(s60.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, win=w, h=h, ts=df["timestamp"].iloc[i],
                                     z1=z1.iloc[i], z5=z5.iloc[i], z10=z10.iloc[i], mn5=mn5.iloc[i],
                                     ratio=s10.iloc[i] / s60.iloc[i], ddz=ddz.iloc[i],
                                     ushort=drift[(coin, h)] - fr))
    d = pd.DataFrame(rows).dropna()
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    wn = d["win"].str[1:].astype(int)
    d["half"] = np.where(wn <= 9, "w1-w9", "w10-w18")

    def summ(g):
        n = len(g); m = g["ushort"].mean()
        dev = g.assign(e=g["ushort"] - m).groupby("day")["e"].sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / n if n > 1 else np.nan
        return pd.Series(dict(n=n, mean=m, t=m / se if se else np.nan))

    out = {}
    sl = []
    for h in H:
        g = d[d["h"] == h]
        for f, sub in [("z1 falls only", g[g["z1"] < 0]), ("mn5 (worst day z, 5d)", g),
                       ("z5 falls only", g[g["z5"] < 0]), ("z10 falls only", g[g["z10"] < 0]),
                       ("ddz", g), ("excess x sign10", g)]:
            col = {"z1 falls only": "z1", "mn5 (worst day z, 5d)": "mn5", "z5 falls only": "z5",
                   "z10 falls only": "z10", "ddz": "ddz"}.get(f)
            if f == "excess x sign10":
                x = (sub["ratio"] - 1).clip(lower=0) * np.sign(sub["z10"])
            else:
                x = sub[col]
            res = stats.linregress(x, sub["ushort"])
            sl.append(dict(h=h, feat=f, n=len(sub), slope=res.slope, t=res.slope / res.stderr))
    out["slopes on short-side features"] = pd.DataFrame(sl)
    d["mnb"] = pd.cut(d["mn5"], [-np.inf, -2, -1.5, -1, 0, np.inf])
    out["by worst day z in 5d"] = d.groupby(["h", "mnb"]).apply(summ).reset_index()
    d["ddb"] = pd.cut(d["ddz"], [-np.inf, -1, -0.5, -0.2, np.inf])
    out["by drawdown z"] = d.groupby(["h", "ddb"]).apply(summ).reset_index()
    big = d[d["mn5"] <= -1.5]
    out["worst day <= -1.5: by half"] = big.groupby(["h", "half"]).apply(summ).reset_index()
    out["worst day <= -1.5 h10: by coin"] = big[big["h"] == 10].groupby("coin").apply(summ)
    out["worst day <= -1.5 h10: by year"] = big[big["h"] == 10].groupby("year").apply(summ)
    dz = d[d["ddz"] <= -0.5]
    out["ddz <= -0.5: by half"] = dz.groupby(["h", "half"]).apply(summ).reset_index()
    return out

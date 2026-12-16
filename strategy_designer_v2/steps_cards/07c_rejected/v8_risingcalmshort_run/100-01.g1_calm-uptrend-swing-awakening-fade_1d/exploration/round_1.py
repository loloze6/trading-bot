import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    H = [1, 3, 5, 10, 20]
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
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            rng = (df["high"] - df["low"]).replace(0, np.nan)
            cl = (df["close"] - df["low"]) / rng
            dd = c / c.rolling(20, min_periods=5).max() - 1
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not rc.iloc[i] or pd.isna(s60.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, win=w, h=h, ts=df["timestamp"].iloc[i],
                                     z1=z1.iloc[i], ratio=s10.iloc[i] / s60.iloc[i],
                                     z10=z10.iloc[i], cl=cl.iloc[i], dd=dd.iloc[i],
                                     ushort=drift[(coin, h)] - fr))
    d = pd.DataFrame(rows).dropna(subset=["z1", "ratio", "ushort"])
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")

    def summ(g):
        dg = g.groupby("day")["ushort"].sum()
        n = len(g)
        m = g["ushort"].mean()
        dev = g.assign(e=g["ushort"] - m).groupby("day")["e"].sum()
        G = len(dg)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / n if n > 1 else np.nan
        return pd.Series(dict(n=n, mean=m, t=m / se if se else np.nan))

    out = {}
    out["all rising calm"] = d.groupby("h").apply(summ)
    d["z1b"] = pd.cut(d["z1"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["by one-day z"] = d.groupby(["h", "z1b"]).apply(summ).reset_index()
    d["rb"] = pd.cut(d["ratio"], [0, 0.8, 1.0, 1.3, np.inf])
    out["by swing ratio"] = d.groupby(["h", "rb"]).apply(summ).reset_index()
    d["z10b"] = pd.cut(d["z10"], [-np.inf, -1, 0, 1, np.inf])
    out["by 10d return z"] = d.groupby(["h", "z10b"]).apply(summ).reset_index()
    hi = d[d["ratio"] > 1]
    hi = hi.assign(sgn=np.where(hi["z10"] < 0, "10d down", "10d up"))
    out["swing awake by 10d sign"] = hi.groupby(["h", "sgn"]).apply(summ).reset_index()
    sl = []
    for h in H:
        g = d[d["h"] == h]
        for f in ["z1", "ratio", "z10", "dd"]:
            gg = g.dropna(subset=[f])
            res = stats.linregress(gg[f], gg["ushort"])
            sl.append(dict(h=h, feat=f, slope=res.slope, t=res.slope / res.stderr, n=len(gg)))
    out["slopes ushort on feature"] = pd.DataFrame(sl)
    out["coins n"] = d[d["h"] == 20].groupby("coin").apply(summ)
    return out

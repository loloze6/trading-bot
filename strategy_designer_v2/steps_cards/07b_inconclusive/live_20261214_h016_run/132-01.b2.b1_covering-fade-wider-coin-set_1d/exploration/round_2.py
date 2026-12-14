import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    H = [1, 3, 5, 10]
    drift, usual = {}, {}
    for coin, wins in data["bars"].items():
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
            usual[(coin, h)] = np.std(vals, ddof=1) if len(vals) > 1 else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            z = r1 / r1.rolling(20).std()
            vr = b["volume"] / b["volume"].rolling(20).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = (b["close"] - b["low"]) / rng
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            n = len(b)
            # grid of 5 bars per window: one case per cell (first qualifying)
            for cell in range(0, n, 5):
                for i in range(cell, min(cell + 5, n)):
                    if reg.iloc[i] and z.iloc[i] >= 1.0:
                        d = dict(coin=coin, win=w, z=z.iloc[i], vr=vr.iloc[i], cl=cl.iloc[i],
                                 day=pd.Timestamp(b["timestamp"].iloc[i]).normalize(),
                                 year=pd.Timestamp(b["timestamp"].iloc[i]).year)
                        for h in H:
                            if i + h < n:
                                tot = c.iloc[i + h] / c.iloc[i] - 1
                                d[f"ex{h}"] = -(tot - drift[(coin, h)])
                        rows.append(d)
                        break
    df = pd.DataFrame(rows)
    def ct(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 3:
            return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean": g[col].mean(), "t": np.nan})
        m = g[col].mean()
        s = (g[col] - m).groupby(g["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / max(G - 1, 1)) / len(g)
        return pd.Series({"n": len(g), "days": G, "mean": m, "t": m / se if se > 0 else np.nan})
    out = {}
    out["z>=1 all"] = pd.DataFrame({f"h{h}": ct(df, f"ex{h}") for h in H})
    df["zb"] = pd.cut(df["z"], [1, 1.5, 2, 99], labels=["z1-1.5", "z1.5-2", "z2+"], right=False)
    out["by z band h5"] = df.groupby("zb").apply(lambda g: ct(g, "ex5"))
    df["cl_t"] = pd.qcut(df["cl"], 3, labels=["cl_low", "cl_mid", "cl_high"])
    out["by close location h5"] = df.groupby("cl_t").apply(lambda g: ct(g, "ex5"))
    out["by close location h1"] = df.groupby("cl_t").apply(lambda g: ct(g, "ex1"))
    df["vr_t"] = pd.qcut(df["vr"], 3, labels=["light", "mid", "heavy"])
    out["by volume h5"] = df.groupby("vr_t").apply(lambda g: ct(g, "ex5"))
    out["by volume h1"] = df.groupby("vr_t").apply(lambda g: ct(g, "ex1"))
    out["by coin h5"] = df.groupby("coin").apply(lambda g: ct(g, "ex5"))
    out["by year h5"] = df.groupby("year").apply(lambda g: ct(g, "ex5"))
    out["spearman vr ex5"] = str(stats.spearmanr(df["vr"], df["ex5"], nan_policy="omit"))
    out["spearman z*vr ex5"] = str(stats.spearmanr(df["z"] * df["vr"], df["ex5"], nan_policy="omit"))
    out["spearman cl ex5"] = str(stats.spearmanr(df["cl"], df["ex5"], nan_policy="omit"))
    return out

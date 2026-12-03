import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    drift = {}
    for coin, wins in bars.items():
        for h in (3, 5, 7):
            rr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rr)
    def tday(g):
        g = g.dropna(subset=["u"])
        if len(g) < 3: return np.nan
        m = g["u"].mean()
        dev = (g["u"] - m).groupby(g["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / len(g)
        return m / se
    out = {}
    for h in (3, 5, 7):
        rows = []
        for coin, wins in bars.items():
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"]
                r1 = c.pct_change()
                vol = r1.rolling(30).std()
                feats = {}
                for L in (3, 5, 7, 10, 14):
                    feats[f"z{L}"] = (c / c.shift(L) - 1) / (vol * np.sqrt(L))
                cc = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")
                ts = pd.to_datetime(df["timestamp"])
                n = len(df)
                for i in range(0, n - h, h):
                    if not cc.iloc[i] or pd.isna(feats["z14"].iloc[i]):
                        continue
                    row = {"coin": coin, "year": ts.iloc[i].year, "day": ts.iloc[i].floor("D"),
                           "u": c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]}
                    for k, v in feats.items():
                        row[k] = v.iloc[i]
                    rows.append(row)
        d = pd.DataFrame(rows)
        sp = {}
        for L in (3, 5, 7, 10, 14):
            s = d[[f"z{L}", "u"]].dropna()
            rho, p = stats.spearmanr(s[f"z{L}"], s["u"])
            sp[f"z{L}"] = f"rho {rho:.3f} p {p:.3f} n {len(s)}"
        out[f"h{h} spearman"] = pd.Series(sp)
        for L in (5, 7):
            d["q"] = pd.qcut(d[f"z{L}"], 4, labels=False)
            tab = []
            for q, g in d.groupby("q"):
                tab.append({"q": q, "n": len(g), "z": g[f"z{L}"].mean(), "u%": 100 * g["u"].mean(),
                            "t": tday(g), "share_up": (g["u"] > 0).mean()})
            out[f"h{h} quartiles z{L}"] = pd.DataFrame(tab).round(3)
        if h in (5, 7):
            f = d[d["z5"] < 0]
            out[f"h{h} z5<0 by coin"] = f.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "u%": 100 * g["u"].mean(), "t": tday(g)})).round(3)
            out[f"h{h} z5<0 by year"] = f.groupby("year").apply(lambda g: pd.Series({"n": len(g), "u%": 100 * g["u"].mean(), "t": tday(g)})).round(3)
            ff = d[d["z5"] < 0].copy()
            ff["half"] = np.where(ff["z5"] < ff["z5"].median(), "deeper", "shallower")
            out[f"h{h} z5<0 halves"] = ff.groupby("half").apply(lambda g: pd.Series({"n": len(g), "z5": g["z5"].mean(), "u%": 100 * g["u"].mean(), "t": tday(g)})).round(3)
            out[f"h{h} z5>0 all"] = pd.Series({"n": (d["z5"] > 0).sum(), "u%": 100 * d.loc[d["z5"] > 0, "u"].mean(), "t": tday(d[d["z5"] > 0])}).round(3)
    return out

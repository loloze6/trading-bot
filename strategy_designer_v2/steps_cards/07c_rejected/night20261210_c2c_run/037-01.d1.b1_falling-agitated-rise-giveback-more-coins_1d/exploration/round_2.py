import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].astype(float).pct_change().dropna())
        drift1 = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h_ = b["high"].astype(float); l_ = b["low"].astype(float)
            o = b["open"].astype(float); v = b["volume"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            df = pd.DataFrame({"z": r / sd, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"].astype(float)})
            rng = (h_ - l_).replace(0, np.nan)
            df["clv"] = (c - l_) / rng
            df["uwick"] = (h_ - np.maximum(c, o)) / rng
            df["rng_sd"] = (rng / c.shift(1)) / sd
            df["vrel"] = v / v.rolling(20, min_periods=10).mean()
            df["p5"] = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            df["p20"] = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            for hh in (1, 3, 5):
                df[f"u{hh}"] = c.shift(-hh) / c - 1 - hh * drift1
            df["coin"] = coin; df["pos"] = np.arange(len(df))
            rows.append(df)
    d = pd.concat(rows, ignore_index=True).dropna(subset=["z", "u1"])
    fa = d[(d.trend == "falling") & (d.agit == "agitated")]
    fo = fa[(fa.z > 0) & (fa.z <= 1)].copy()

    def summ(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean_%": 100 * x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out = {}
    for var in ["clv", "uwick", "rng_sd", "vrel", "p5", "p20"]:
        q = pd.qcut(fo[var], 3, labels=["low", "mid", "high"], duplicates="drop")
        res = []
        for hh in (1, 3):
            g = fo[(fo.pos % hh) == 0]
            qq = q.loc[g.index]
            t = g.groupby(qq)[f"u{hh}"].apply(summ).unstack()
            t["h"] = hh
            res.append(t)
        out[f"FA ordinary rise by {var} tercile"] = pd.concat(res)
    # forecast cases (fc<0) on grids
    fcs = []
    for hh in (1, 3, 5):
        g = d[(d.fc < 0) & ((d.pos % hh) == 0)]
        s = summ(g[f"u{hh}"]); s["h"] = hh; fcs.append(s)
    out["forecast cases, unusual long dir by h"] = pd.DataFrame(fcs)
    # all FA days: which situations precede falls? by p5 tercile, h=1,3
    res = []
    for hh in (1, 3):
        g = fa[(fa.pos % hh) == 0]
        q = pd.qcut(g.p5, 5, labels=False, duplicates="drop")
        t = g.groupby(q)[f"u{hh}"].apply(summ).unstack(); t["h"] = hh; res.append(t)
    out["FA all days by prior 5d swing-scaled return quintile"] = pd.concat(res)
    return out

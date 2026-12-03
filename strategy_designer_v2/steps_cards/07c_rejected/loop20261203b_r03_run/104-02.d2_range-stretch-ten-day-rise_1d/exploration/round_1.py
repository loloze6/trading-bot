import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    rows = []
    hs = [1, 3, 5, 10, 20]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in hs:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            ret = c.pct_change()
            sd = ret.rolling(20).std()
            hi3 = b["high"].rolling(3).max()
            lo3 = b["low"].rolling(3).min()
            r3 = (hi3 - lo3) / c / sd
            r1 = (b["high"] - b["low"]) / c / sd
            pos3 = (c - lo3) / (hi3 - lo3)
            ret3 = c / c.shift(3) - 1
            ret20 = c / c.shift(20) - 1
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            n = len(b)
            for h in hs:
                for i in range(0, n - h, h):
                    if not inreg.iloc[i] or np.isnan(r3.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, year=yr.iloc[i], h=h, r3=r3.iloc[i], r1=r1.iloc[i],
                                     pos3=pos3.iloc[i], ret3=ret3.iloc[i], ret20=ret20.iloc[i],
                                     fc=b["forecast"].iloc[i], ex=fr - drift[(coin, h)], tot=fr))
    df = pd.DataFrame(rows)
    out = {}
    out["cells per h"] = df.groupby("h").size()
    # quintiles of r3 per horizon
    q = []
    for h in hs:
        d = df[df.h == h].copy()
        d["q"] = pd.qcut(d["r3"], 5, labels=False, duplicates="drop")
        g = d.groupby("q")["ex"].agg(["mean", "count"])
        g["h"] = h
        q.append(g.reset_index())
        sl = stats.linregress(d["r3"], d["ex"])
        out[f"slope r3 h{h}"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(d)}; corr r1 {stats.spearmanr(d['r1'], d['ex'])[0]:.3f}; pos3 {stats.spearmanr(d['pos3'], d['ex'], nan_policy='omit')[0]:.3f}; ret3 {stats.spearmanr(d['ret3'], d['ex'], nan_policy='omit')[0]:.3f}"
    out["quintile excess by h"] = pd.concat(q).round(4)
    d10 = df[df.h == 10].copy()
    d10["q"] = pd.qcut(d10["r3"], 3, labels=["lo", "mid", "hi"])
    out["h10 by coin x tercile"] = d10.pivot_table(index="coin", columns="q", values="ex", aggfunc="mean").round(4)
    out["h10 by year x tercile"] = d10.pivot_table(index="year", columns="q", values="ex", aggfunc=["mean", "count"]).round(4)
    d10["p"] = pd.qcut(d10["pos3"], 3, labels=["nearLow", "mid", "nearHigh"])
    out["h10 range tercile x close position"] = d10.pivot_table(index="p", columns="q", values="ex", aggfunc=["mean", "count"]).round(4)
    d5 = df[df.h == 5].copy()
    d5["q"] = pd.qcut(d5["r3"], 3, labels=["lo", "mid", "hi"])
    d5["p"] = pd.qcut(d5["pos3"], 3, labels=["nearLow", "mid", "nearHigh"])
    out["h5 range tercile x close position"] = d5.pivot_table(index="p", columns="q", values="ex", aggfunc=["mean", "count"]).round(4)
    d10["r20"] = pd.qcut(d10["ret20"], 3, labels=["lo", "mid", "hi"])
    out["h10 range tercile x 20d return"] = d10.pivot_table(index="r20", columns="q", values="ex", aggfunc=["mean", "count"]).round(4)
    out["mean total h10 / ex"] = f"{d10.tot.mean():.4f} / {d10.ex.mean():.4f}"
    return out

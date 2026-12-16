import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            b["ret1"] = r
            b["q20"] = r.rolling(20).std()
            b["q60"] = r.rolling(60).std()
            b["qratio"] = b["q20"] / b["q60"] - 1
            up = (r > 0).astype(float)
            v = b["volume"].astype(float)
            b["upvol10"] = (v * up).rolling(10).sum() / v.rolling(10).sum()
            b["upvol20"] = (v * up).rolling(20).sum() / v.rolling(20).sum()
            b["updays20"] = up.rolling(20).mean()
            b["ret20p"] = c / c.shift(20) - 1
            for h in (5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b[["coin","win","pos","inreg","forecast","qratio","upvol10","upvol20","updays20","ret20p","f5","f10","f20"]])
    d = pd.concat(rows)
    out = {}
    # drift per coin per horizon over all windows on grid
    res = []
    for h in (5, 10, 20):
        g = d[d["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        gr = g[g["inreg"]].dropna(subset=["ex"])
        for feat in ("forecast","qratio","upvol10","upvol20","updays20","ret20p"):
            s = gr.dropna(subset=[feat])
            if len(s) > 10:
                lr = stats.linregress(s[feat], s["ex"])
                res.append({"h": h, "feat": feat, "n": len(s), "slope": lr.slope, "t": lr.slope/lr.stderr, "corr": lr.rvalue})
        out[f"mean ex h{h}"] = pd.Series({"n": len(gr), "mean_ex": gr["ex"].mean(), "t": gr["ex"].mean()/gr["ex"].std()*np.sqrt(len(gr)), "mean_tot": gr[f"f{h}"].mean()})
    out["slopes"] = pd.DataFrame(res)
    # quintiles of upvol20 at h=5 and h=10 in regime
    for h in (5, 10):
        g = d[(d["pos"] % h == 0)].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        gr = g[g["inreg"]].dropna(subset=["ex","upvol20","qratio"])
        gr["uq"] = pd.qcut(gr["upvol20"], 4, labels=False)
        gr["qq"] = pd.qcut(gr["qratio"], 4, labels=False)
        out[f"upvol20 quart h{h}"] = gr.groupby("uq")["ex"].agg(["count","mean","std"])
        out[f"qratio quart h{h}"] = gr.groupby("qq")["ex"].agg(["count","mean","std"])
        gr["resid_up"] = gr["upvol20"] - np.polyval(np.polyfit(gr["updays20"], gr["upvol20"], 1), gr["updays20"])
        lr = stats.linregress(gr["resid_up"], gr["ex"])
        out[f"upvol resid of updays h{h}"] = pd.Series({"n": len(gr), "slope": lr.slope, "t": lr.slope/lr.stderr})
    # per coin, h=10 upvol20 slope
    g = d[(d["pos"] % 10 == 0)].copy()
    drift = g.groupby("coin")["f10"].mean(); g["ex"] = g["f10"] - g["coin"].map(drift)
    gr = g[g["inreg"]].dropna(subset=["ex","upvol20","qratio"])
    pc = []
    for coin, s in gr.groupby("coin"):
        if len(s) > 8:
            a = stats.linregress(s["upvol20"], s["ex"]); q = stats.linregress(s["qratio"], s["ex"])
            pc.append({"coin": coin, "n": len(s), "mean_ex": s["ex"].mean(), "t_upvol": a.slope/a.stderr, "t_quiet": q.slope/q.stderr})
    out["per coin h10"] = pd.DataFrame(pc)
    return out

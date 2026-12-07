def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            v = b["volume"].astype(float); c = b["close"].astype(float)
            feats = {}
            for L in [10, 30, 60]:
                feats[f"g{L}"] = np.log(v.rolling(L).mean() / v.shift(L).rolling(L).mean())
            feats["ret30"] = c / c.shift(30) - 1
            n = len(b)
            for h in [5, 10, 20]:
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if i + h >= n: continue
                    d = dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                             yr=str(b["timestamp"].iloc[i])[:4],
                             tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i], r=fwd.iloc[i])
                    for k, s in feats.items(): d[k] = s.iloc[i]
                    rows.append(d)
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby(["coin", "h"])["r"].transform("mean")
    df["ex"] = df["r"] - df["drift"]
    def tclus(s, d):
        G = d.nunique()
        if G < 3: return np.nan
        mu = s.mean(); dev = (s - mu).groupby(d).sum()
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / len(s)
        return mu / se
    res = []
    for reg in [("rising", "agitated"), ("rising", "calm")]:
        sub = df[(df.tr == reg[0]) & (df.ag == reg[1])]
        for h in [5, 10, 20]:
            for L in ["g10", "g30", "g60"]:
                g = sub[sub.h == h].dropna(subset=[L, "ex"])
                if len(g) < 20: continue
                z = (g[L] - g[L].mean()) / g[L].std()
                s = z * g["ex"]
                res.append(dict(reg=" ".join(reg), h=h, feat=L, n=len(g), days=g.day.nunique(),
                                rho=round(stats.spearmanr(g[L], g["ex"])[0], 3),
                                growth_x_ex_pct=round(s.mean()*100, 3), t=round(tclus(s, g["day"]), 2),
                                t_signgrow=round(tclus(np.sign(g[L]) * g["ex"], g["day"]), 2)))
    out["growth graded vs excess (z x ex)"] = pd.DataFrame(res)
    ra = df[(df.tr == "rising") & (df.ag == "agitated")].dropna(subset=["g30", "ex"])
    for h in [10, 20]:
        g = ra[ra.h == h]
        z = (g["g30"] - g["g30"].mean()) / g["g30"].std()
        s = z * g["ex"]
        out[f"RA h{h} g30 by coin"] = pd.DataFrame({"n": s.groupby(g.coin).size(),
            "mean_pct": (s.groupby(g.coin).mean()*100).round(3)})
        out[f"RA h{h} g30 by year"] = pd.DataFrame({"n": s.groupby(g.yr).size(),
            "mean_pct": (s.groupby(g.yr).mean()*100).round(3)})
    g = ra[ra.h == 10].dropna(subset=["ret30"]).copy()
    g["retq"] = pd.qcut(g["ret30"], 2, labels=["ret30 low", "ret30 high"])
    g["gq"] = np.where(g["g30"] > 0, "grown", "shrunk")
    out["RA h10 grown/shrunk x past30 return"] = g.groupby(["retq", "gq"]).agg(
        n=("ex", "size"), ex_pct=("ex", lambda s: s.mean()*100), raw_pct=("r", lambda s: s.mean()*100)).round(3)
    return out

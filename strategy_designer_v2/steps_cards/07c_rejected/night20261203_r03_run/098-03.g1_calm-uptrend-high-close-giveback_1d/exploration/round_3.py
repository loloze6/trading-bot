def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    out = {}
    drift = {}
    for h in (1, 2, 3):
        for coin, wins in bars.items():
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr)
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]
            rng = hi - lo
            clv = ((c - lo) / rng).where(rng > 0, 0.5)
            r1 = c.pct_change()
            sw = r1.rolling(20, min_periods=10).std()
            r5 = c / c.shift(5) - 1
            r5s = r5 / (sw * np.sqrt(5))
            r3 = c.shift(1) / c.shift(4) - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in (1, 2, 3):
                for ph in range(h):
                    for i in range(ph, len(b) - h, h):
                        if not rc.iloc[i]:
                            continue
                        fr = c.iloc[i + h] / c.iloc[i] - 1
                        rows.append(dict(coin=coin, w=w, h=h, ph=ph, day=b["timestamp"].iloc[i],
                                         clv=clv.iloc[i], r5s=r5s.iloc[i], r3=r3.iloc[i], r1=r1.iloc[i],
                                         ex=fr - drift[(coin, h)]))
    d = pd.DataFrame(rows).dropna(subset=["clv", "r5s"])
    # stretch-after-pullback: clv times minus prior 5-day scaled return
    d["pb"] = d["clv"] * (-d["r5s"]).clip(lower=0)
    d["clv_x_negr5"] = d["clv"] * (-d["r5s"])
    def clt(g, x):
        g = g.dropna(subset=[x, "ex"])
        X = g[x] - g[x].mean(); y = g["ex"] - g["ex"].mean()
        b = (X * y).sum() / (X * X).sum()
        e = y - b * X
        s = (X * e).groupby(g["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (X * X).sum()
        return pd.Series({"n": len(g), "days": G, "slope": b, "t_day": b / se})
    res = []
    for (h, ph), g in d.groupby(["h", "ph"]):
        for x in ("clv", "pb", "clv_x_negr5", "r5s"):
            r = clt(g, x); r["h"] = h; r["ph"] = ph; r["var"] = x; res.append(r)
    out["slopes_by_h_phase"] = pd.DataFrame(res)
    def summ(g):
        n = len(g); m = g["ex"].mean(); s = g["ex"].std()
        return pd.Series({"n": n, "mean_ex_pct": 100 * m, "t": m / (s / np.sqrt(n)) if n > 2 else np.nan})
    d2 = d[d.h == 2]
    hc = d2[d2.clv > 0.7]
    hc = hc.assign(r5q=pd.qcut(hc["r5s"].rank(method="first"), 4, labels=False))
    out["h2_bothph_clv>0.7_by_r5s_quartile"] = hc.groupby("r5q").apply(summ)
    neg = hc[hc.r5s < 0]
    out["h2_clv>0.7_r5neg_by_window"] = neg.groupby("w").apply(summ)
    out["h2_clv>0.7_r5neg_by_coin"] = neg.groupby("coin").apply(summ)
    out["h2_clv>0.7_r5neg_by_phase"] = neg.groupby("ph").apply(summ)
    lc = d2[d2.clv <= 0.7]
    out["h2_clv<=0.7_by_r5sign"] = lc.groupby(lc.r5s < 0).apply(summ)
    return out

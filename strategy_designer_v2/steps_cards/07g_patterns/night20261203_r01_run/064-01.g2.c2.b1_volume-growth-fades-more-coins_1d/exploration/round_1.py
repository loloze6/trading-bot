def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            b["w"] = w; b["coin"] = coin; b["pos"] = np.arange(len(b))
            for h in (5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            for k in (3, 5, 10, 20):
                b[f"r{k}"] = c / c.shift(k) - 1
            b["vlr"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            b["vlr10"] = np.log(v.rolling(10).mean() / v.shift(10).rolling(30).mean())
            rng = (b["high"] - b["low"]) / c
            b["rng"] = rng
            b["rngz"] = rng / rng.rolling(20).mean()
            b["clpos"] = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["nearhi"] = c / b["high"].rolling(20).max() - 1
            b["vol20"] = c.pct_change().rolling(20).std()
            b["volchg"] = b["vol20"] / c.pct_change().rolling(60).std()
            b["vday"] = np.log(v / v.rolling(20).mean())
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    feats = ["r3", "r5", "r10", "r20", "vlr", "vlr10", "rng", "rngz", "clpos", "nearhi", "vol20", "volchg", "vday"]
    res = []
    for h in (5, 10, 20):
        drift = df[df.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        g = df[(df.pos % h == 0) & df.ra].copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        for f in feats:
            s = g[[f, "ex"]].dropna()
            if len(s) < 20: continue
            r, p = stats.pearsonr(s[f], s["ex"])
            q = pd.qcut(s[f].rank(method="first"), 3, labels=False)
            m = s.groupby(q)["ex"].mean()
            t = r * np.sqrt((len(s) - 2) / (1 - r * r))
            res.append(dict(h=h, feat=f, n=len(s), corr=round(r, 3), t=round(t, 2),
                            lowT=round(m.iloc[0] * 100, 2), midT=round(m.iloc[1] * 100, 2), hiT=round(m.iloc[2] * 100, 2)))
        out[f"mean ex h{h} (pct), n"] = f"{g['ex'].mean()*100:.2f} / {g['ex'].notna().sum()}"
    out["feature vs excess fwd return, rising agitated"] = pd.DataFrame(res)
    ra = df[df.ra]
    out["RA bars per coin"] = ra.groupby("coin").size()
    out["RA bars by window count"] = ra.groupby("w").size()
    d1 = ra.dropna(subset=["f5"])
    out["RA 1d-ahead by weekday"] = df[df.ra].assign(f1=lambda x: x.groupby(["coin", "w"])["close"].shift(-1) / x["close"] - 1).groupby("wd")["f1"].agg(["mean", "count"])
    # book daily returns in regime
    dl = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            b = data["bars"][coin][w]
            d = d.copy(); d["coin"] = coin; d["w"] = w
            d["ra"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values[:len(d)] if len(b) == len(d) else np.nan
            d["alloc"] = b["postRebalance_current_allocation"].values[:len(d)] if len(b) == len(d) else np.nan
            dl.append(d)
    dd = pd.concat(dl, ignore_index=True)
    dd["nb"] = dd.groupby(["coin", "w"])["book_return"].shift(-1)
    dd["nc"] = dd.groupby(["coin", "w"])["coin_return"].shift(-1)
    x = dd[dd.ra == True].dropna(subset=["nc"])
    x["side"] = np.sign(x["alloc"])
    out["RA next-day coin return by alloc side"] = x.groupby("side")["nc"].agg(["mean", "count", "std"])
    out["RA next-day coin ret mean, t"] = f"{x['nc'].mean()*100:.3f} / {stats.ttest_1samp(x['nc'], 0).statistic:.2f}"
    return out

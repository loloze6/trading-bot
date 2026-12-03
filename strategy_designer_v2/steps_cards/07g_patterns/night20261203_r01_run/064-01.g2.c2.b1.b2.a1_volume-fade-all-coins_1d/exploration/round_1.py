def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            lr = np.log(c).diff()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["ra"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            f["r5p"] = c / c.shift(5) - 1
            f["r20p"] = c / c.shift(20) - 1
            f["r60p"] = c / c.shift(60) - 1
            f["vg"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            f["vspike"] = np.log(v / v.shift(1).rolling(30).mean())
            f["rv20"] = lr.rolling(20).std()
            f["rvratio"] = np.log(lr.rolling(10).std() / lr.rolling(60).std())
            f["dhigh60"] = c / c.rolling(60).max() - 1
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            f["clv"] = (c - b["low"]) / rng
            f["wide"] = np.log(rng / c / (rng / c).shift(1).rolling(30).mean())
            f["stretch20"] = f["r20p"] / (f["rv20"] * np.sqrt(20))
            f["weekday"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            f["year"] = pd.to_datetime(b["timestamp"]).dt.year.values
            for h in (5, 10, 20):
                f[f"fr{h}"] = c.shift(-h) / c - 1
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    feats = ["r5p","r20p","r60p","vg","vspike","rv20","rvratio","dhigh60","clv","wide","stretch20"]
    res = []
    for h in (5, 10, 20):
        g = A[(A["pos"] % h == 0) & A[f"fr{h}"].notna()].copy()
        drift = g.groupby("coin")[f"fr{h}"].mean()
        g["ex"] = g[f"fr{h}"] - g["coin"].map(drift)
        gr = g[g["ra"]]
        out[f"h{h} RA cases, mean ex, t"] = f"{len(gr)} {gr['ex'].mean():.4f} {stats.ttest_1samp(gr['ex'],0).statistic:.2f}"
        for ft in feats:
            s = gr[[ft, "ex"]].dropna()
            if len(s) < 20: continue
            rho, p = stats.spearmanr(s[ft], s["ex"])
            q = pd.qcut(s[ft].rank(method="first"), 3, labels=False)
            m = s.groupby(q)["ex"].mean()
            res.append({"h": h, "feat": ft, "n": len(s), "rho": round(rho,3), "p": round(p,4),
                        "lowT": round(m.iloc[0],4), "midT": round(m.iloc[1],4), "highT": round(m.iloc[2],4)})
    out["feature vs excess fwd return in rising agitated"] = pd.DataFrame(res)
    g = A[(A["pos"] % 10 == 0) & A["fr10"].notna()].copy()
    drift = g.groupby("coin")["fr10"].mean(); g["ex"] = g["fr10"] - g["coin"].map(drift)
    gr = g[g["ra"]]
    out["h10 RA by year"] = gr.groupby("year")["ex"].agg(["count","mean"])
    out["h10 RA by coin"] = gr.groupby("coin")["ex"].agg(["count","mean"])
    g1 = A[A["ra"] & A["fr5"].notna()]
    out["RA all-bars by weekday fr1 proxy"] = g1.groupby("weekday")["r5p"].count()
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, win=w))
    D = pd.concat(dd)
    out["book daily by coin"] = D.groupby("coin")["book_return"].agg(["count","mean","std"])
    out["share RA bars"] = float(A["ra"].mean())
    return out

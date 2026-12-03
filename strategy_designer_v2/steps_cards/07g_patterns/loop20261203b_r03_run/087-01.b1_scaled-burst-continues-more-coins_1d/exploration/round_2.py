def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30).std()
            rng = (b["high"] - b["low"]).astype(float) / c
            b["wrng"] = rng / sd30
            b["wrng3"] = rng.rolling(3).mean() / sd30
            b["wrng5"] = rng.rolling(5).mean() / sd30
            b["rngexp"] = rng.rolling(3).mean() / rng.rolling(30).mean()
            b["s1"] = r1 / sd30
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["w"] = w; b["pos"] = np.arange(len(b))
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    def clus_t(d, col="ex"):
        s = d.groupby("day")[col].sum()
        n = len(d)
        m = d[col].mean()
        se = np.sqrt((s - s.index.map(d.groupby("day").size()) * m).pow(2).sum()) / n
        return m, m / se, n, len(s)
    res = []; byc = []; byy = []; tert = []
    for h in (1, 2, 3, 5):
        for off in range(h):
            g = B[((B["pos"] - off) % h == 0)].copy()
            drift = B[(B["pos"] % h == 0)].groupby("coin")[f"f{h}"].mean()
            g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
            for reg in ("ra", "not"):
                gg = g[g["ra"]] if reg == "ra" else g[~g["ra"]]
                for f in ["wrng", "wrng3", "wrng5", "rngexp"]:
                    d = gg[[f, "ex", "day", "coin", "yr", "s1", "clv"]].dropna()
                    if len(d) < 30: continue
                    rho, p = stats.spearmanr(d[f], d["ex"])
                    z = (d[f] - d[f].mean()) / d[f].std()
                    d = d.assign(prod=z * d["ex"])
                    m, t, n, nd = clus_t(d, "prod")
                    res.append(dict(h=h, off=off, reg=reg, feat=f, n=n, rho=round(rho, 3), p=round(p, 4), slope_t=round(t, 2)))
                    if reg == "ra" and off == 0 and f == "wrng" and h == 3:
                        for cc, dc in d.groupby("coin"):
                            r_, p_ = stats.spearmanr(dc[f], dc["ex"]); byc.append(dict(coin=cc, n=len(dc), rho=r_))
                        for yy, dc in d.groupby("yr"):
                            r_, p_ = stats.spearmanr(dc[f], dc["ex"]); byy.append(dict(yr=yy, n=len(dc), rho=r_))
                        q = pd.qcut(d[f], 3, labels=False)
                        up = d["s1"] > 0
                        tert = d.groupby([q, up])["ex"].agg(["mean", "count"])
                        hi = d[q == 2]
                        out["top tercile wrng: ex mean, t, n, days"] = pd.Series(clus_t(hi, "ex"))
                        out["top tercile wrng by clv half"] = hi.groupby(hi["clv"] > 0.5)["ex"].agg(["mean", "count"])
    R = pd.DataFrame(res)
    out["range features vs excess (ra and not, grid offsets)"] = R[R["reg"] == "ra"].reset_index(drop=True)
    out["outside ra"] = R[(R["reg"] == "not") & (R["off"] == 0)].reset_index(drop=True)
    out["wrng h3 by coin"] = pd.DataFrame(byc)
    out["wrng h3 by year"] = pd.DataFrame(byy)
    out["wrng tercile x up-day (h3, ra)"] = tert
    return out

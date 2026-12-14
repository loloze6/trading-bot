def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in (5, 10, 20):
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in ws.items():
            d = df.reset_index(drop=True).copy()
            c = d["close"]
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(d)),
                "ca": (d["regime_trend"] == "choppy") & (d["regime_agitation"] == "agitated"),
                "ret5": c / c.shift(5) - 1, "ret20": c / c.shift(20) - 1, "ret60": c / c.shift(60) - 1,
                "vol20": r1.rolling(20).std(),
                "rng": (d["high"] - d["low"]) / c,
                "clv": (c - d["low"]) / (d["high"] - d["low"]).replace(0, np.nan),
                "dhigh20": c / d["high"].rolling(20).max() - 1,
                "dlow20": c / d["low"].rolling(20).min() - 1,
                "vrel": d["volume"] / d["volume"].rolling(20).mean(),
                "r1": r1,
                "wd": pd.to_datetime(d["timestamp"]).dt.weekday,
            })
            f["volchg"] = f["vol20"] / r1.rolling(60).std()
            f["rngrel"] = f["rng"] / f["rng"].rolling(20).mean()
            for h in (5, 10, 20):
                f[f"fw{h}"] = (c.shift(-h) / c - 1) - drift[(coin, h)]
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)
    out = {}
    out["share ca"] = float(F["ca"].mean())
    out["ca bars"] = int(F["ca"].sum())
    feats = ["ret5", "ret20", "ret60", "vol20", "volchg", "rng", "rngrel", "clv", "dhigh20", "dlow20", "vrel", "r1"]
    res = []
    for h in (5, 10, 20):
        G = F[F["ca"] & (F["pos"] % h == 0)].dropna(subset=[f"fw{h}"])
        res.append(("ALL", h, "all", len(G), G[f"fw{h}"].mean(), stats.ttest_1samp(G[f"fw{h}"], 0)[0], np.nan))
        for ft in feats:
            g = G.dropna(subset=[ft])
            if len(g) < 30:
                continue
            q = pd.qcut(g[ft], 3, labels=["lo", "mid", "hi"])
            rho = stats.spearmanr(g[ft], g[f"fw{h}"])[0]
            for lab in ["lo", "hi"]:
                x = g.loc[q == lab, f"fw{h}"]
                res.append((ft, h, lab, len(x), x.mean(), stats.ttest_1samp(x, 0)[0] if len(x) > 2 else np.nan, rho))
    out["ca grid fwd (drift-removed) by feature tercile"] = pd.DataFrame(res, columns=["feat", "h", "terc", "n", "mean", "t", "spearman"]).round(4)
    # day-level all bars of ca (overlapping) weekday next-day return
    G1 = F[F["ca"]].dropna(subset=["fw5"])
    nd = F.groupby(["coin", "w"])["r1"].shift(-1)
    F["nd"] = nd
    wdt = F[F["ca"]].groupby("wd")["nd"].agg(["count", "mean", "std"])
    wdt["t"] = wdt["mean"] / (wdt["std"] / np.sqrt(wdt["count"]))
    out["ca next-day by weekday"] = wdt.round(4)
    out["ca by window count/fw20 grid"] = F[F["ca"] & (F["pos"] % 20 == 0)].groupby("w")["fw20"].agg(["count", "mean"]).round(4)
    return out

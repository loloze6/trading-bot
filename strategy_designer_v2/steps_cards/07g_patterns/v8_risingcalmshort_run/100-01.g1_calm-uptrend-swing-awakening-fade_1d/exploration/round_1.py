def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (5, 10, 20):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd60 = r.rolling(60, min_periods=30).std()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["ts"] = pd.to_datetime(b["timestamp"])
            f["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            f["z1"] = r / sd60
            f["z5"] = (c / c.shift(5) - 1) / (sd60 * np.sqrt(5))
            f["z20"] = (c / c.shift(20) - 1) / (sd60 * np.sqrt(20))
            f["dhi20"] = (c / c.rolling(20, min_periods=10).max() - 1) / sd60
            f["dma50"] = (c / c.rolling(50, min_periods=30).mean() - 1) / sd60
            f["vr"] = r.rolling(10).std() / sd60
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            f["cloc"] = (b["close"] - b["low"]) / rng
            f["volr"] = np.log(b["volume"] / b["volume"].rolling(30, min_periods=15).mean())
            f["wd"] = f["ts"].dt.weekday
            for h in (5, 10, 20):
                fr = c.shift(-h) / c - 1
                f[f"u{h}"] = -(fr - drift[(coin, h)])  # short direction unusual
                f[f"g{h}"] = (f["pos"] % h == 0)
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)
    rc = F[F.rc]
    out = {}
    out["rc share"] = pd.Series({"bars": len(F), "rc bars": len(rc), "rc per coin": str(rc.groupby("coin").size().to_dict())})
    def ct(d, col):
        g = d.groupby(d["ts"].dt.floor("D"))[col].sum()
        n = len(d); m = d[col].mean()
        dev = d.groupby(d["ts"].dt.floor("D")).apply(lambda x: (x[col] - m).sum())
        G = len(dev)
        se = np.sqrt((dev**2).sum()) / n * np.sqrt(G / max(G - 1, 1))
        return m, m / se if se > 0 else np.nan, n
    tab = []
    for h in (5, 10, 20):
        d = rc[rc[f"g{h}"]].dropna(subset=[f"u{h}"])
        m, t, n = ct(d, f"u{h}")
        tab.append(("all", h, "-", m, t, n))
        for feat in ["z1", "z5", "z20", "dhi20", "dma50", "vr", "cloc", "volr"]:
            dd = d.dropna(subset=[feat])
            if len(dd) < 20: continue
            rho, p = stats.spearmanr(dd[feat], dd[f"u{h}"])
            q = pd.qcut(dd[feat].rank(method="first"), 3, labels=["lo", "mid", "hi"])
            for lab in ["lo", "hi"]:
                m, t, n = ct(dd[q == lab], f"u{h}")
                tab.append((feat, h, lab, m, t, n))
            tab.append((feat, h, f"rho={rho:.3f}", np.nan, rho / np.sqrt((1 - rho**2) / (len(dd) - 2)), len(dd)))
    out["short unusual by feature tercile"] = pd.DataFrame(tab, columns=["feat", "h", "grp", "mean_short", "t", "n"]).round(4).iloc[:40]
    out["part2"] = pd.DataFrame(tab, columns=["feat", "h", "grp", "mean_short", "t", "n"]).round(4).iloc[40:]
    d = rc[rc["g5"]].dropna(subset=["u5"])
    out["weekday u5"] = d.groupby("wd")["u5"].agg(["mean", "count"]).round(4)
    out["window u20 rc"] = rc[rc.g20].groupby("win")["u20"].agg(["mean", "count"]).round(4)
    return out

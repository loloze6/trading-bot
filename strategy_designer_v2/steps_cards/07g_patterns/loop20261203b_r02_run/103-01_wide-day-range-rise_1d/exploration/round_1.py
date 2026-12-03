def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    coin_mean = {}
    for coin, wins in data["bars"].items():
        allr = {}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            for h in (1, 3, 5, 10):
                idx = np.arange(0, len(b) - h, h)
                allr.setdefault(h, []).extend(list(c[idx + h] / c[idx] - 1))
        coin_mean[coin] = {h: np.mean(v) for h, v in allr.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = b["high"] - b["low"]
            b["rr"] = rng / rng.rolling(20, min_periods=20).mean() - 1
            b["dret"] = b["close"] / b["close"].shift(1) - 1
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["r5p"] = b["close"] / b["close"].shift(5) - 1
            b["r20p"] = b["close"] / b["close"].shift(20) - 1
            vol20 = b["dret"].rolling(20, min_periods=15).std()
            b["r5z"] = b["r5p"] / (vol20 * np.sqrt(5))
            b["r20z"] = b["r20p"] / (vol20 * np.sqrt(20))
            b["vr"] = b["volume"] / b["volume"].rolling(20, min_periods=20).mean()
            b["dz"] = b["dret"] / vol20
            b["hi20"] = (b["close"] - b["low"].rolling(20).min()) / (b["high"].rolling(20).max() - b["low"].rolling(20).min())
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            c = b["close"].values
            n = len(b)
            for h in (1, 3, 5, 10):
                f = np.full(n, np.nan)
                f[: n - h] = c[h:] / c[: n - h] - 1
                b[f"f{h}"] = f - coin_mean[coin][h]
                b[f"g{h}"] = (np.arange(n) % h) == 0
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    cc = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")].copy()
    out = {}
    out["n cc bars, coins"] = f"{len(cc)} bars; " + str(cc.coin.value_counts().to_dict())
    def dayt(s, ts):
        d = pd.DataFrame({"v": s.values, "t": ts.values}).dropna()
        g = d.groupby("t")["v"].sum()
        n = len(d); m = d["v"].mean()
        se = np.sqrt((g - g.index.map(lambda x: 0)).pow(2).sum() - 0) if False else None
        # clustered se of mean
        dev = (d["v"] - m).groupby(d["t"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return m, (m / se if se > 0 else np.nan), n, len(dev)
    feats = ["rr", "dz", "clv", "r5z", "r20z", "vr", "hi20"]
    res = []
    for h in (1, 5, 10):
        g = cc[cc[f"g{h}"]]
        for f in feats:
            sub = g[[f, f"f{h}", "timestamp"]].dropna()
            q = pd.qcut(sub[f], 3, labels=False, duplicates="drop")
            for k in sorted(q.unique()):
                s = sub[q == k]
                m, t, n, nd = dayt(s[f"f{h}"], s["timestamp"])
                res.append({"h": h, "feat": f, "tercile": k, "mean%": round(100 * m, 3), "t": round(t, 2), "n": n})
    out["terciles by feature"] = pd.DataFrame(res)
    # correlations (spearman) on 5-grid
    g = cc[cc["g5"]]
    cr = []
    for f in feats:
        s = g[[f, "f5"]].dropna()
        r, p = stats.spearmanr(s[f], s["f5"])
        cr.append({"feat": f, "rho": round(r, 3), "p": round(p, 4), "n": len(s)})
    out["spearman f5"] = pd.DataFrame(cr)
    # weekday on 1-day all cc bars
    wd = cc.groupby("wd")["f1"].agg(["mean", "count", "std"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["count"]))
    out["weekday f1"] = wd.round(4)
    yr = cc[cc.g5].groupby("yr")["f5"].agg(["mean", "count"]).round(4)
    out["year f5"] = yr
    # wide day by direction
    g5 = cc[cc.g5 & cc.rr.notna()]
    g5 = g5.assign(wide=g5.rr > 0, up=g5.dret > 0)
    out["wide x up f5"] = g5.groupby(["wide", "up"])["f5"].agg(["mean", "count"]).round(4)
    return out

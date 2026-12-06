def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean 5-bar return over all windows grid (holding)
        allr = {h: [] for h in (3, 5, 10)}
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; rng = (b["high"] - b["low"]) / c
            b["rr"] = rng / rng.shift(1).rolling(20).mean()
            b["ret1"] = c.pct_change()
            b["clv"] = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["ret5p"] = c / c.shift(5) - 1
            b["ret20p"] = c / c.shift(20) - 1
            b["vol_r"] = b["volume"] / b["volume"].shift(1).rolling(20).mean()
            b["dd20"] = c / c.rolling(20).max() - 1
            b["up20"] = c / c.rolling(20).min() - 1
            b["sd20"] = c.pct_change().rolling(20).std()
            b["sd_ratio"] = b["sd20"] / c.pct_change().rolling(60).std()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            for h in (3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
                g = b.iloc[::h][f"f{h}"].dropna()
                allr[h] += list(g)
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            frames.append(b)
        for b in frames:
            for h in (3, 5, 10):
                b[f"x{h}"] = b[f"f{h}"] - np.mean(allr[h])
                b[f"u{h}"] = np.std(allr[h])
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    cc = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")].copy()
    cc["day"] = pd.to_datetime(cc["timestamp"]).dt.floor("D")
    out["n choppy calm bars by coin"] = cc.groupby("coin").size()
    def summ(sub, h):
        s = sub.dropna(subset=[f"x{h}"])
        d = s.groupby("day")[f"x{h}"].sum()
        n_days = len(d)
        m = s[f"x{h}"].mean()
        se = np.sqrt((d - 0).pow(2).sum() - 0) / len(s) if len(s) else np.nan
        # clustered se: sum of per-day deviations
        dev = (s[f"x{h}"] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev**2).sum()) / len(s) if len(s) > 1 else np.nan
        return pd.Series({"n": len(s), "days": n_days, "mean%": 100*m, "t": m/se if se else np.nan,
                          "str": (s[f"x{h}"]/s[f"u{h}"]).mean()})
    g5 = cc[cc["pos"] % 5 == 0]
    out["all cc grid5"] = summ(g5, 5)
    feats = ["rr", "ret1", "clv", "ret5p", "ret20p", "vol_r", "dd20", "up20", "sd_ratio"]
    res = {}
    for f in feats:
        s = g5.dropna(subset=[f, "x5"])
        r, p = stats.spearmanr(s[f], s["x5"])
        res[f] = {"rho": r, "p": p, "n": len(s)}
        q = pd.qcut(s[f], 3, labels=["lo", "mid", "hi"], duplicates="drop")
        for lab in ["lo", "mid", "hi"]:
            z = summ(s[q == lab], 5)
            res[f][f"{lab}_mean%"] = z["mean%"]; res[f][f"{lab}_t"] = z["t"]
    out["features vs x5 (grid5, cc)"] = pd.DataFrame(res).T
    res = {}
    for h in (3, 10):
        gh = cc[cc["pos"] % h == 0]
        for f in feats:
            s = gh.dropna(subset=[f, f"x{h}"])
            q = pd.qcut(s[f], 3, labels=["lo", "mid", "hi"], duplicates="drop")
            r = {}
            for lab in ["lo", "hi"]:
                z = summ(s[q == lab], h)
                r[f"{lab}_mean%"] = z["mean%"]; r[f"{lab}_t"] = z["t"]
            r["rho"] = stats.spearmanr(s[f], s[f"x{h}"])[0]
            res[f"h{h}_{f}"] = r
    out["features h3/h10"] = pd.DataFrame(res).T
    out["weekday x5"] = g5.groupby("wd").apply(lambda s: summ(s, 5))
    out["window x5"] = g5.groupby("win").apply(lambda s: summ(s, 5))
    out["coin x5"] = g5.groupby("coin").apply(lambda s: summ(s, 5))
    return out

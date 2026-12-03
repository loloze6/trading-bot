def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [3, 5, 10, 20]
    rows = []
    for coin, wins in data["bars"].items():
        # drift per horizon over all windows
        drift = {}
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["z1"] = r / sd30
            f["z5"] = (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))
            f["z20"] = (c / c.shift(20) - 1) / (sd30 * np.sqrt(20))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            f["clv"] = (c - b["low"]) / rng
            f["rngz"] = (rng / c) / (rng / c).rolling(30, min_periods=20).mean()
            f["dhi20"] = (c / b["high"].rolling(20, min_periods=10).max() - 1) / sd30
            f["volz"] = b["volume"] / b["volume"].rolling(30, min_periods=20).mean()
            f["vol_lvl"] = sd30
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in H:
                fr = c.shift(-h) / c - 1
                f[f"u{h}"] = -(fr - drift[h])  # short-side unusual
                f[f"g{h}"] = (f["pos"] % h == 0)
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    rc = df[df["rc"]]
    out["rc bars per coin"] = rc.groupby("coin").size()
    def tab(feat, q=5):
        res = []
        for h in H:
            s = rc[rc[f"g{h}"]].dropna(subset=[feat, f"u{h}"])
            if len(s) < 30: continue
            s = s.copy(); s["q"] = pd.qcut(s[feat].rank(method="first"), q, labels=False)
            for qq, g in s.groupby("q"):
                v = g[f"u{h}"]
                res.append({"h": h, "q": qq, "featmean": g[feat].mean(), "n": len(v),
                            "short_unusual": v.mean(), "t": v.mean() / (v.std() / np.sqrt(len(v))) if len(v) > 2 else np.nan})
            rho, p = stats.spearmanr(s[feat], s[f"u{h}"])
            res.append({"h": h, "q": "rho", "featmean": rho, "n": len(s), "short_unusual": np.nan, "t": p})
        return pd.DataFrame(res)
    for feat in ["z1", "z5", "z20", "dhi20", "rngz", "vol_lvl", "volz"]:
        out[f"quint {feat}"] = tab(feat)
    # weekday, h=5 grid not suitable; use daily 1-day short return
    rc1 = rc.copy()
    out["weekday next-3d short unusual"] = rc[rc["g3"]].groupby("wd")["u3"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    out["by window u20"] = rc[rc["g20"]].groupby("win")["u20"].agg(["count", "mean"])
    return out

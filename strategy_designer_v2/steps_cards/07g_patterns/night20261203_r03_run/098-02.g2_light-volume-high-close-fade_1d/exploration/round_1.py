def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allret = {2: [], 5: []}
        frames = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            c = b["close"]; o = b["open"]; h = b["high"]; l = b["low"]; v = b["volume"]
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=10).std()
            b["loc"] = (c - l) / (h - l).replace(0, np.nan)
            b["volr"] = v / v.shift(1).rolling(20, min_periods=10).mean()
            b["r1z"] = r1 / sd
            b["r5z"] = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            b["r20z"] = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            b["dist_hi20"] = c / h.rolling(20, min_periods=10).max() - 1
            b["range_z"] = ((h - l) / c) / ((h - l) / c).shift(1).rolling(20, min_periods=10).mean()
            b["upwick"] = (h - np.maximum(o, c)) / (h - l).replace(0, np.nan)
            b["vol_ratio_sd"] = r1.rolling(5).std() / sd
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["win"] = w; b["coin"] = coin
            b["pos"] = np.arange(len(b))
            for H in (2, 5):
                fr = c.shift(-H) / c - 1
                b[f"f{H}"] = fr
                allret[H].append(fr[b["pos"] % H == 0].dropna())
            frames.append(b)
        bb = pd.concat(frames)
        for H in (2, 5):
            m = pd.concat(allret[H]).mean()
            bb[f"x{H}"] = -(bb[f"f{H}"] - m)  # short-direction excess
        rows.append(bb)
    d = pd.concat(rows)
    d["day"] = pd.to_datetime(d["timestamp"]).dt.floor("D")
    rc = d[(d.regime_trend == "rising") & (d.regime_agitation == "calm")]
    out = {"rc bars": len(rc), "rc coin counts": rc.coin.value_counts()}

    def tab(feat, H=2, q=5):
        s = rc[(rc.pos % H == 0)].dropna(subset=[feat, f"x{H}"]).copy()
        s["q"] = pd.qcut(s[feat], q, labels=False, duplicates="drop")
        res = []
        for k, g in s.groupby("q"):
            dd = g.groupby("day")[f"x{H}"].sum()
            n = len(g)
            t = g[f"x{H}"].mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) * (len(dd) / n) if len(dd) > 2 else np.nan
            res.append({"q": k, "lo": g[feat].min(), "hi": g[feat].max(), "n": n,
                        "mean_x_short": g[f"x{H}"].mean(), "t": t})
        return pd.DataFrame(res).round(4)

    for f in ["loc", "volr", "r1z", "r5z", "r20z", "dist_hi20", "range_z", "upwick", "vol_ratio_sd"]:
        out[f"{f} H2"] = tab(f, 2)
    for f in ["r5z", "r20z", "dist_hi20", "range_z"]:
        out[f"{f} H5"] = tab(f, 5)
    s = rc[rc.pos % 2 == 0].dropna(subset=["x2"])
    out["weekday H2"] = s.groupby("wd")["x2"].agg(["count", "mean"]).round(4)
    out["window H2"] = s.groupby("win")["x2"].agg(["count", "mean"]).round(4)
    out["coin H2"] = s.groupby("coin")["x2"].agg(["count", "mean"]).round(4)
    return out

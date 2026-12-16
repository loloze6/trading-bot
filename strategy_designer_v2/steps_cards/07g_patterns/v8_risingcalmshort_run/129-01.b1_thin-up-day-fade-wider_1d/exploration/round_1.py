def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = (np.mean(allr), np.std(allr, ddof=1)) if allr else (np.nan, np.nan)
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            f = pd.DataFrame({"coin": coin, "win": w})
            f["pos"] = np.arange(len(b))
            f["ts"] = pd.to_datetime(b["timestamp"])
            f["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f["r1"] = c.pct_change()
            f["r5"] = c / c.shift(5) - 1
            f["r20"] = c / c.shift(20) - 1
            f["lvol"] = np.log(v / v.shift(1).rolling(30).mean())
            f["vol20"] = c.pct_change().rolling(20).std()
            f["z1"] = f["r1"] / f["vol20"]
            f["z5"] = f["r5"] / (f["vol20"] * np.sqrt(5))
            f["dhi"] = c / c.rolling(20).max() - 1
            f["dhi60"] = c / c.rolling(60).max() - 1
            rng = (b["high"] - b["low"])
            f["clv"] = (c - b["low"]) / rng.replace(0, np.nan)
            f["width"] = (rng / c) / f["vol20"]
            f["fwd"] = c.shift(-H) / c - 1
            f["alloc"] = b["postRebalance_current_allocation"].values
            f["fc"] = b["forecast"].values
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    d["grid"] = (d["pos"] % H == 0)
    d["adj"] = -(d["fwd"] - d["coin"].map(lambda x: drift[x][0]))  # short direction
    d["day"] = d["ts"].dt.floor("D")
    d["wd"] = d["ts"].dt.dayofweek
    s = d[d["rc"] & d["grid"] & d["fwd"].notna()].copy()
    out = {}
    def tday(x):
        g = x.groupby("day")["adj"].sum() if len(x) else pd.Series(dtype=float)
        n = len(x); D = len(g)
        if n < 5 or D < 3: return np.nan
        m = x["adj"].mean()
        dev = (x["adj"] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
        return m / se
    def table(col, q=5):
        x = s.dropna(subset=[col]).copy()
        x["q"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
        r = x.groupby("q").apply(lambda g: pd.Series({"lo": g[col].min(), "hi": g[col].max(), "n": len(g), "days": g["day"].nunique(), "short_adj_%": 100*g["adj"].mean(), "t": tday(g)}))
        sl = stats.linregress(x[col], x["adj"])
        r.loc["slope_t"] = [np.nan, np.nan, len(x), np.nan, np.nan, sl.slope / sl.stderr]
        return r
    out["all rising calm grid"] = pd.Series({"n": len(s), "days": s["day"].nunique(), "short_adj_%": 100*s["adj"].mean(), "t": tday(s)})
    for col in ["r1", "z1", "z5", "r20", "dhi", "dhi60", "clv", "width", "lvol", "vol20"]:
        out["q " + col] = table(col)
    up = s[s["r1"] > 0]
    s_backup = s
    s = up; out["up days lvol"] = table("lvol"); out["up days z1"] = table("z1"); out["up days clv"] = table("clv")
    s = s_backup
    out["weekday"] = s.groupby("wd").apply(lambda g: pd.Series({"n": len(g), "short_adj_%": 100*g["adj"].mean(), "t": tday(g)}))
    out["by coin"] = s.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "short_adj_%": 100*g["adj"].mean(), "t": tday(g)}))
    out["by window"] = s.groupby("win").apply(lambda g: pd.Series({"n": len(g), "short_adj_%": 100*g["adj"].mean(), "t": tday(g)}))
    out["drift"] = pd.DataFrame(drift, index=["mean5", "sd5"]).T
    return out

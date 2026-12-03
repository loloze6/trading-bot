def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            df = pd.DataFrame({"coin": coin, "win": w})
            df["pos"] = np.arange(len(b))
            df["fc"] = b["forecast"].values
            df["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            df["tr"] = b["regime_trend"].values; df["ag"] = b["regime_agitation"].values
            rng = (h - l).replace(0, np.nan)
            df["cl"] = ((c - l) / rng).values
            df["r1"] = c.pct_change().values
            df["r5"] = (c / c.shift(5) - 1).values
            df["r20"] = (c / c.shift(20) - 1).values
            df["width"] = (rng / c).values
            vol20 = c.pct_change().rolling(20).std()
            df["vol20"] = vol20.values
            df["wrel"] = (rng / c / vol20).values
            df["z1"] = (c.pct_change() / vol20).values
            df["z5"] = (df["r5"] / (vol20 * np.sqrt(5))).values
            df["z20"] = (df["r20"] / (vol20.values * np.sqrt(20)))
            df["dist_max20"] = (c / c.rolling(20).max() - 1).values
            df["f1"] = (c.shift(-1) / c - 1).values
            df["f3"] = (c.shift(-3) / c - 1).values
            df["f5"] = (c.shift(-5) / c - 1).values
            df["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            df["year"] = pd.to_datetime(b["timestamp"]).dt.year.values
            df["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["r1"].mean()
    d["drift"] = d["coin"].map(drift)
    for hz in (1, 3, 5):
        d[f"s{hz}"] = -(d[f"f{hz}"] - hz * d["drift"])  # short-direction excess
    fc = d[(d.tr == "falling") & (d.ag == "calm")].copy()
    out = {}
    out["regime counts"] = d.groupby(["tr", "ag"]).size()
    def tab(g, col, key):
        x = g.dropna(subset=[col, key])
        r = x.groupby(pd.qcut(x[col], 5, duplicates="drop"))[key].agg(["mean", "count", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        return r[["mean", "count", "t"]]
    for col in ["cl", "z1", "z5", "z20", "wrel", "dist_max20", "vol20"]:
        out[f"FC s1 by {col}"] = tab(fc, col, "s1")
    # 3 day non-overlapping
    fc3 = fc[fc.pos % 3 == 0]
    for col in ["z1", "z5", "z20", "dist_max20"]:
        out[f"FC s3 grid by {col}"] = tab(fc3, col, "s3")
    out["FC s1 by weekday"] = fc.groupby("wd")["s1"].agg(["mean", "count"])
    out["FC s1 by year"] = fc.groupby("year")["s1"].agg(["mean", "count"])
    out["FC s1 by coin"] = fc.groupby("coin")["s1"].agg(["mean", "count"])
    # correlation tests
    res = {}
    for col in ["cl", "z1", "z5", "z20", "wrel", "dist_max20", "vol20"]:
        x = fc.dropna(subset=[col, "s1"])
        res[col] = stats.spearmanr(x[col], x["s1"])[0]
    out["FC spearman with s1"] = pd.Series(res)
    # book on falling calm: daily return grouped by coin
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    # coin drift per horizon (non-overlapping grid, all windows)
    def drift(coin, h):
        rs = []
        for w, df in bars[coin].items():
            c = df["close"].values
            for i in range(0, len(c) - h, h):
                rs.append(c[i + h] / c[i] - 1)
        return np.mean(rs) if rs else np.nan, (np.std(rs, ddof=1) if len(rs) > 1 else np.nan)
    rows = []
    for coin in bars:
        dr = {h: drift(coin, h) for h in (3, 5, 10, 20)}
        for w, df in bars[coin].items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            f = df["forecast"].values
            raw = df.get("debug_info.components.break_depth.last_history_value")
            raw = raw.values if raw is not None else np.full(len(df), np.nan)
            n = len(df)
            for g in range(0, n, 10):
                idx = [i for i in range(g, min(g + 10, n)) if f[i] <= -2]
                if not idx:
                    continue
                i = idx[0]
                r = {"coin": coin, "window": w, "pos": i, "fc": f[i], "raw": raw[i],
                     "trend": df["regime_trend"].iloc[i], "year": pd.Timestamp(df["timestamp"].iloc[i]).year,
                     "dayk": str(pd.Timestamp(df["timestamp"].iloc[i]).floor("D").value)}
                # days since first short in this episode
                j = i
                while j > 0 and f[j - 1] < 0:
                    j -= 1
                r["age"] = i - j
                for h in (3, 5, 10, 20):
                    if i + h < n:
                        r[f"x{h}"] = -(c[i + h] / c[i] - 1 - dr[h][0])
                        r[f"tot{h}"] = -(c[i + h] / c[i] - 1)
                    else:
                        r[f"x{h}"] = np.nan
                        r[f"tot{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    def tday(s, keys):
        z = pd.DataFrame({"v": s, "k": keys}).dropna()
        dd = z.groupby("k")["v"].sum()
        m = z["v"].mean()
        dev = (z["v"] - m).groupby(z["k"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(z)
        return pd.Series({"n": len(z), "days": len(dd), "mean": m, "t": m / se if se > 0 else np.nan})
    out["horizons"] = pd.DataFrame({h: tday(d[f"x{h}"], d["dayk"]) for h in ("3", "5", "10", "20")} if False else
                                    {h: tday(d[f"x{h}"], d["dayk"]) for h in (3, 5, 10, 20)}).T
    out["total_by_h"] = pd.DataFrame({h: tday(d[f"tot{h}"], d["dayk"]) for h in (3, 5, 10, 20)}).T
    out["by_coin"] = d.groupby("coin").apply(lambda g: tday(g["x10"], g["dayk"]))
    out["by_window"] = d.groupby("window").apply(lambda g: tday(g["x10"], g["dayk"]))
    out["by_trend"] = d.groupby("trend").apply(lambda g: tday(g["x10"], g["dayk"]))
    d["fq"] = pd.qcut(d["fc"].abs().rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["by_fc_quart"] = d.groupby("fq").apply(lambda g: tday(g["x10"], g["dayk"]))
    d["rq"] = pd.qcut(d["raw"].rank(method="first"), 4, labels=["r1", "r2", "r3", "r4"])
    out["by_raw_quart"] = d.groupby("rq").apply(lambda g: tday(g["x10"], g["dayk"]))
    d["ageb"] = pd.cut(d["age"], [-1, 0, 5, 20, 1000], labels=["0", "1-5", "6-20", ">20"])
    out["by_age"] = d.groupby("ageb").apply(lambda g: tday(g["x10"], g["dayk"]))
    out["raw_fc_corr_x10"] = pd.Series({"spearman_raw": stats.spearmanr(d["raw"], d["x10"], nan_policy="omit")[0],
                                        "spearman_absfc": stats.spearmanr(d["fc"].abs(), d["x10"], nan_policy="omit")[0]})
    return out

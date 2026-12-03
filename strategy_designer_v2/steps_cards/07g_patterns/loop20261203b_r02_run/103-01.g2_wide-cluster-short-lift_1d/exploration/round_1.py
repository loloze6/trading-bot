def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean 3-bar return over all windows (grid)
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        cm = np.mean(allr) if allr else np.nan
        csd = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, h, l, o, v = b["close"], b["high"], b["low"], b["open"], b["volume"]
            rng = (h - l) / c
            m20 = rng.rolling(20).mean()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "r1": rng / m20 - 1,
                "r3": rng.rolling(3).mean() / m20 - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "ret1": c.pct_change(),
                "ret5": c / c.shift(5) - 1,
                "ret10": c / c.shift(10) - 1,
                "ret20": c / c.shift(20) - 1,
                "pos20": (c - l.rolling(20).min()) / (h.rolling(20).max() - l.rolling(20).min()),
                "vol_r": v / v.rolling(20).mean() - 1,
                "ma50": c / c.rolling(50).mean() - 1,
                "fc": b["forecast"],
                "alloc": b["postRebalance_current_allocation"],
                "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek,
                "cc": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
            })
            f["fwd"] = c.shift(-H) / c - 1
            f["ex"] = (f["fwd"] - cm) / csd
            f["exr"] = f["fwd"] - cm
            f["year"] = pd.to_datetime(b["timestamp"]).dt.year
            g = f.iloc[np.arange(0, len(f), H)]
            rows.append(g)
    D = pd.concat(rows)
    D = D[D["cc"] & D["fwd"].notna()]
    out = {"n_cases": len(D), "mean_exr": D["exr"].mean()}
    feats = ["r1", "r3", "clv", "ret1", "ret5", "ret10", "ret20", "pos20", "vol_r", "ma50"]
    cor = []
    for x in feats:
        s = D[[x, "exr"]].dropna()
        r, p = stats.spearmanr(s[x], s["exr"])
        sl = stats.linregress(s[x], s["exr"])
        cor.append([x, len(s), r, sl.slope / sl.stderr])
    out["corr"] = pd.DataFrame(cor, columns=["feat", "n", "spearman", "ols_t"]).round(3)
    q = []
    for x in feats:
        s = D[[x, "exr"]].dropna()
        s["q"] = pd.qcut(s[x], 5, labels=False, duplicates="drop")
        gg = s.groupby("q")["exr"].agg(["mean", "std", "count"])
        for k, r_ in gg.iterrows():
            q.append([x, k, r_["count"], r_["mean"] * 100, r_["mean"] / (r_["std"] / np.sqrt(r_["count"]))])
    out["quint"] = pd.DataFrame(q, columns=["feat", "q", "n", "mean_pct", "t"]).round(2)
    out["by_wd"] = D.groupby("wd")["exr"].agg(["mean", "count"]).round(4)
    out["by_year"] = D.groupby("year")["exr"].agg(["mean", "count"]).round(4)
    out["by_coin"] = D.groupby("coin")["exr"].agg(["mean", "count"]).round(4)
    # interaction: wide day by close location
    s = D[["r1", "clv", "exr"]].dropna().copy()
    s["wide"] = s["r1"] > s["r1"].median()
    s["clvh"] = pd.cut(s["clv"], [-0.01, 0.33, 0.67, 1.01], labels=["low", "mid", "high"])
    out["wide_x_clv"] = s.groupby(["wide", "clvh"])["exr"].agg(["mean", "count"]).round(4)
    s = D[["r3", "ret5", "exr"]].dropna().copy()
    s["wide"] = s["r3"] > 0
    s["dn"] = s["ret5"] < 0
    out["wide3_x_ret5neg"] = s.groupby(["wide", "dn"])["exr"].agg(["mean", "count"]).round(4)
    return out

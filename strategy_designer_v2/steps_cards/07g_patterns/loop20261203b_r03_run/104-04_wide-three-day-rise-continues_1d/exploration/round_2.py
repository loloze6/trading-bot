def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            v = b["volume"].astype(float)
            b["r1"] = c.pct_change()
            b["r3"] = c / c.shift(3) - 1
            avg20 = (h - l).rolling(20).mean()
            b["mult3"] = (h.rolling(3).max() - l.rolling(3).min()) / avg20
            b["dist_hi20"] = c / h.rolling(20).max() - 1
            b["dist_hi10"] = c / h.rolling(10).max() - 1
            b["dist_hi40"] = c / h.rolling(40).max() - 1
            b["vol20"] = b["r1"].rolling(20).std()
            b["dist_hi20_v"] = b["dist_hi20"] / b["vol20"]
            b["vratio"] = v.rolling(3).mean() / v.rolling(20).mean()
            b["fwd5"] = c.shift(-5) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    g = d[d["pos"] % 5 == 0].dropna(subset=["fwd5"])
    drift = g.groupby("coin")["fwd5"].mean()
    d["ex5"] = d["fwd5"] - d["coin"].map(drift)
    out = {}
    # robustness across grid offsets
    res = []
    for off in range(5):
        gr = d[(d["pos"] % 5 == off) & d["inreg"]].dropna(subset=["ex5"])
        for col in ["dist_hi20", "dist_hi10", "dist_hi40", "dist_hi20_v", "mult3", "vratio", "vol20"]:
            x = gr.dropna(subset=[col])
            r, p = stats.spearmanr(x[col], x["ex5"])
            sl = stats.linregress(x[col], x["ex5"])
            res.append((off, col, round(r, 3), round(sl.slope / sl.stderr, 2), len(x)))
    res = pd.DataFrame(res, columns=["off", "col", "rho", "t_slope", "n"])
    out["offsets"] = res.pivot(index="col", columns="off", values="rho")
    out["offsets_t"] = res.pivot(index="col", columns="off", values="t_slope")
    gr = d[(d["pos"] % 5 == 0) & d["inreg"]].dropna(subset=["ex5", "dist_hi20"])
    out["hi20_coin"] = gr.groupby("coin").apply(lambda x: pd.Series({"rho": stats.spearmanr(x["dist_hi20"], x["ex5"])[0], "n": len(x)}))
    out["hi20_win"] = gr.groupby("win").apply(lambda x: pd.Series({"rho": stats.spearmanr(x["dist_hi20"], x["ex5"])[0] if len(x) > 3 else np.nan, "n": len(x)}))
    # up3 and mult3 within offsets
    r2 = []
    for off in range(5):
        x = d[(d["pos"] % 5 == off) & d["inreg"] & (d["r3"] > 0)].dropna(subset=["ex5", "mult3"])
        r, p = stats.spearmanr(x["mult3"], x["ex5"])
        r2.append((off, round(r, 3), len(x), round(x["ex5"].mean(), 4)))
    out["up3_mult3_off"] = pd.DataFrame(r2, columns=["off", "rho", "n", "mean_ex5"])
    # partial: mult3 vs dist_hi20 correlation
    out["corr_mult3_hi20"] = float(gr[["mult3", "dist_hi20"]].corr(method="spearman").iloc[0, 1])
    # book days: days in regime, book return quintiles of coin past 20d dist
    return out

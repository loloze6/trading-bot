def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "f2": c.shift(-2) / c - 1, "f5": c.shift(-5) / c - 1, "f10": c.shift(-10) / c - 1,
                "ret30": c / c.shift(30) - 1,
                "ret30s": (c / c.shift(30) - 1) / (r1.rolling(60).std() * np.sqrt(30)),
                "dist_hi30": c / c.rolling(30).max() - 1,
                "dist_hi30s": (c / c.rolling(30).max() - 1) / r1.rolling(60).std(),
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "ret60": c / c.shift(60) - 1,
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            f["pos"] = np.arange(len(f))
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    feats = ["ret30", "ret30s", "dist_hi30", "dist_hi30s", "clv", "ret60"]
    res = []
    for H, col in [(2, "f2"), (5, "f5"), (10, "f10")]:
        for off in range(H if H <= 5 else 5):
            g = d[((d["pos"] - off) % H == 0) & d[col].notna()]
            drift = g.groupby("coin")[col].mean()
            g = g.assign(ex=g[col] - g["coin"].map(drift))
            gr = g[g["reg"]]
            for ft in feats:
                x = gr[[ft, "ex"]].dropna()
                if len(x) < 20:
                    continue
                rho, p = stats.spearmanr(x[ft], x["ex"])
                sl = stats.linregress(x[ft], x["ex"])
                res.append([H, off, ft, len(x), round(rho, 3), round(sl.slope / sl.stderr, 2)])
    r = pd.DataFrame(res, columns=["H", "off", "feat", "n", "rho", "t_ols"])
    out["by grid offset"] = r.groupby(["H", "feat"]).agg(n=("n", "mean"), rho_mean=("rho", "mean"),
                                                         rho_min=("rho", "min"), rho_max=("rho", "max"),
                                                         t_mean=("t_ols", "mean"))
    # all regime bars, day-clustered, 5d: per-window and per-coin spearman for ret30 and clv
    g = d[d["f5"].notna()].copy()
    drift = g.groupby("coin")["f5"].mean()
    g["ex"] = g["f5"] - g["coin"].map(drift)
    gr = g[g["reg"]]
    pw = []
    for (k, v) in gr.groupby("win"):
        row = [k, len(v)]
        for ft in ["ret30", "dist_hi30", "clv"]:
            x = v[[ft, "ex"]].dropna()
            row.append(round(stats.spearmanr(x[ft], x["ex"])[0], 2) if len(x) > 10 else np.nan)
        pw.append(row)
    out["per window rho (all regime bars, 5d)"] = pd.DataFrame(pw, columns=["win", "n", "ret30", "dist_hi30", "clv"])
    pc = []
    for (k, v) in gr.groupby("coin"):
        row = [k, len(v)]
        for ft in ["ret30", "dist_hi30", "clv"]:
            x = v[[ft, "ex"]].dropna()
            row.append(round(stats.spearmanr(x[ft], x["ex"])[0], 2) if len(x) > 10 else np.nan)
        pc.append(row)
    out["per coin rho (all regime bars, 5d)"] = pd.DataFrame(pc, columns=["coin", "n", "ret30", "dist_hi30", "clv"])
    # terciles of ret30 on all regime bars, mean ex and day count
    x = gr[["ret30", "ex", "day"]].dropna()
    x["q"] = pd.qcut(x["ret30"], 3, labels=False)
    out["ret30 terciles 5d ex % (all regime bars, overlapping)"] = x.groupby("q").agg(
        n=("ex", "size"), days=("day", "nunique"), mean=("ex", lambda s: s.mean() * 100),
        ret30_mean=("ret30", lambda s: s.mean() * 100))
    return out

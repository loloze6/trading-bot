def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [3, 5, 10]
    drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            c = b["close"].values; n = len(c)
            for h in H:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: np.mean(allr[h]) for h in H}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r1 = c.pct_change()
            hi10 = b["high"].rolling(10).max(); lo10 = b["low"].rolling(10).min()
            f = pd.DataFrame({
                "coin": coin, "w": w, "i": np.arange(len(c)),
                "inreg": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values,
                "r1": r1, "r20": c / c.shift(20) - 1,
                "pos10": (c - lo10) / (hi10 - lo10),
                "maxfall10": (-r1).rolling(10).max(),
                "clv": (c - b["low"]) / (b["high"] - b["low"]),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            f["vol30"] = r1.rolling(30).std()
            for h in H:
                f[f"y{h}"] = c.shift(-h) / c - 1 - drift[coin][h]
            f["n"] = len(c)
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    reg = d[d["inreg"]].copy()

    def grid_stats(df, feat, h, invert=False):
        # average over grid offsets 0..h-1: rho and day-clustered slope t (offset 0 is the workflow's grid)
        res = []
        for off in range(h):
            s = df[((df["i"] - off) % h == 0)][[feat, f"y{h}", "day"]].dropna()
            if len(s) < 20: continue
            x = s[feat].values; y = s[f"y{h}"].values
            x = (x - x.mean()) / x.std()
            beta = np.sum(x * (y - y.mean())) / np.sum(x * x)
            e = y - y.mean() - beta * x
            g = pd.DataFrame({"d": s["day"].values, "u": x * e}).groupby("d")["u"].sum()
            se = np.sqrt(np.sum(g ** 2)) / np.sum(x * x)
            res.append({"off": off, "n": len(s), "rho": stats.spearmanr(s[feat], y)[0], "t": beta / se})
        r = pd.DataFrame(res)
        return {"n0": int(r["n"].iloc[0]), "t_off0": round(r["t"].iloc[0], 2), "mean_t_offsets": round(r["t"].mean(), 2),
                "min_t": round(r["t"].min(), 2), "max_t": round(r["t"].max(), 2), "mean_rho": round(r["rho"].mean(), 3)}

    res = []
    for feat in ["pos10", "maxfall10", "clv", "r1", "r20"]:
        for h in H:
            for lab, sub in [("all", reg), ("down", reg[reg["r1"] < 0]), ("up", reg[reg["r1"] > 0])]:
                st = grid_stats(sub, feat, h); st.update({"feat": feat, "h": h, "set": lab}); res.append(st)
    out["slope_t_over_offsets"] = pd.DataFrame(res)[["feat", "h", "set", "n0", "t_off0", "mean_t_offsets", "min_t", "max_t", "mean_rho"]]

    # robustness by coin and year: down days, pos10 vs y3 / y5 (overlapping, spearman only, info)
    dn = reg[reg["r1"] < 0].dropna(subset=["pos10", "y5"])
    out["down_pos10_y5_by_coin"] = dn.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["pos10"], g["y5"])[0]}))
    out["down_pos10_y5_by_year"] = dn.groupby("yr").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["pos10"], g["y5"])[0]}))
    mf = reg.dropna(subset=["maxfall10", "y10"])
    out["maxfall_y10_by_coin"] = mf.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["maxfall10"], g["y10"])[0]}))
    out["maxfall_y10_by_year"] = mf.groupby("yr").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["maxfall10"], g["y10"])[0]}))
    r20 = reg.dropna(subset=["r20", "y10"])
    out["r20_y10_by_coin"] = r20.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g["r20"], g["y10"])[0]}))
    # Tuesday next-day by coin and year
    reg["y1"] = reg.groupby(["coin", "w"])["y3"].transform(lambda s: s) * 0
    tmp = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].reset_index(drop=True)
            tmp.append(pd.DataFrame({"coin": coin, "w": w, "nx": (c.shift(-1) / c - 1).values}))
    nx = pd.concat(tmp, ignore_index=True)
    d["nx"] = nx["nx"].values
    reg = d[d["inreg"]]
    tue = reg[reg["wd"] == 1].dropna(subset=["nx"])
    out["tue_by_coin"] = tue.groupby("coin")["nx"].agg(["count", "mean"])
    out["tue_by_year"] = tue.groupby("yr")["nx"].agg(["count", "mean"])
    out["tue_all_bars_any_regime"] = d.dropna(subset=["nx"]).groupby("wd")["nx"].agg(["count", "mean"])
    return out

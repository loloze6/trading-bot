def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            o = b["open"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r1 = c.pct_change()
            vol20 = np.log(c).diff().rolling(20).std()
            f = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]), "pos": np.arange(len(b)),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "r1": r1, "r1s": r1 / vol20,
                "r3s": (c / c.shift(3) - 1) / (vol20 * np.sqrt(3)),
                "r5s": (c / c.shift(5) - 1) / (vol20 * np.sqrt(5)),
                "lvr": np.log(v / v.shift(1).rolling(30).mean()),
                "near_hi": c / hi.rolling(20).max() - 1,
                "near_hi_s": (c / hi.rolling(20).max() - 1) / vol20,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "fwd": c.shift(-H) / c - 1,
            })
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    grid = d[d["pos"] % H == 0].dropna(subset=["fwd"])
    drift = grid.groupby("coin")["fwd"].mean()
    usual = grid.groupby("coin")["fwd"].std()
    g = grid[grid["rc"]].copy()
    g["unus"] = g["fwd"] - g["coin"].map(drift)
    g["early"] = g["wn"] <= 14
    out = {}
    res = {}
    for col in ["r1s", "r3s", "r5s", "near_hi", "near_hi_s", "clv", "lvr"]:
        x = g.dropna(subset=[col])
        rho, p = stats.spearmanr(x[col], x["unus"])
        lr = stats.linregress(x[col], x["unus"])
        lo_half = x[x[col] <= x[col].median()]
        rho_e = stats.spearmanr(x[x.early][col], x[x.early]["unus"])[0]
        rho_l = stats.spearmanr(x[~x.early][col], x[~x.early]["unus"])[0]
        res[col] = {"rho": rho, "p": p, "slope_t": lr.slope / lr.stderr, "n": len(x),
                    "low_half_mean": lo_half["unus"].mean(),
                    "low_half_t": stats.ttest_1samp(lo_half["unus"], 0).statistic,
                    "rho_w<=14": rho_e, "rho_w>14": rho_l,
                    "rho_btc_only": stats.spearmanr(x[x.coin == "BTCUSD"][col], x[x.coin == "BTCUSD"]["unus"])[0],
                    "rho_non_btc": stats.spearmanr(x[x.coin != "BTCUSD"][col], x[x.coin != "BTCUSD"]["unus"])[0]}
    out["graded readings, rising calm grid"] = pd.DataFrame(res).T
    # down days: size graded, and volume on down days
    dn = g[g["r1"] < 0].dropna(subset=["r1s", "lvr"])
    up = g[g["r1"] > 0].dropna(subset=["r1s", "lvr"])
    out["down days"] = pd.Series({"n": len(dn), "mean": dn["unus"].mean(),
        "t": stats.ttest_1samp(dn["unus"], 0).statistic,
        "rho size": stats.spearmanr(dn["r1s"], dn["unus"])[0],
        "p size": stats.spearmanr(dn["r1s"], dn["unus"])[1],
        "rho lvr": stats.spearmanr(dn["lvr"], dn["unus"])[0],
        "p lvr": stats.spearmanr(dn["lvr"], dn["unus"])[1]})
    out["up days"] = pd.Series({"n": len(up), "mean": up["unus"].mean(),
        "t": stats.ttest_1samp(up["unus"], 0).statistic,
        "thin mean": up[up.lvr < 0]["unus"].mean(), "thin n": (up.lvr < 0).sum(),
        "heavy mean": up[up.lvr >= 0]["unus"].mean(),
        "t thin-heavy": stats.ttest_ind(up[up.lvr < 0]["unus"], up[up.lvr >= 0]["unus"], equal_var=False).statistic})
    # down-day quintiles of r1s
    q = pd.qcut(g.dropna(subset=["r1s"])["r1s"], 5, labels=False)
    x = g.dropna(subset=["r1s"])
    out["r1s quintile: mean, t, n"] = x.groupby(q)["unus"].agg(
        mean="mean", n="count", t=lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
    q2 = pd.qcut(x["near_hi"], 5, labels=False)
    out["near_hi quintile: mean, t, n"] = x.groupby(q2)["unus"].agg(
        mean="mean", n="count", t=lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
    return out

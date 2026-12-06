def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r1 = c.pct_change()
            up = (r1 > 0).astype(int)
            run = up.groupby((up != up.shift()).cumsum()).cumsum() * up
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "fwd10": c.shift(-10) / c - 1,
                "fwd5": c.shift(-5) / c - 1,
                "vol20": r1.rolling(20).std(),
                "volratio": r1.rolling(10).std() / r1.rolling(60).std(),
                "dist50": c / c.rolling(50).mean() - 1,
                "dist20": c / c.rolling(20).mean() - 1,
                "zstretch": (c / c.rolling(20).mean() - 1) / r1.rolling(20).std(),
                "rng5": ((h - l) / c).rolling(5).mean() / ((h - l) / c).rolling(60).mean(),
                "upwick5": ((h - np.maximum(o, c)) / (h - l)).rolling(5).mean(),
                "uprun": run,
                "vspike": v / v.rolling(30).median(),
                "i": np.arange(len(b)),
            })
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    for hz, col in [(5, "fwd5"), (10, "fwd10")]:
        g = d[d.i % hz == 0].dropna(subset=[col])
        drift = g.groupby("coin")[col].mean()
        ra = g[g.ra].copy()
        ra["ex"] = ra[col] - ra["coin"].map(drift)
        res = {}
        for x in ["vol20","volratio","dist50","dist20","zstretch","rng5","upwick5","uprun","vspike"]:
            s = ra.dropna(subset=[x])
            if len(s) < 40: continue
            q = pd.qcut(s[x].rank(method="first"), 3, labels=["lo","mid","hi"])
            m = s.groupby(q)["ex"].mean()
            rho, p = stats.spearmanr(s[x], s.ex)
            res[x] = {"lo": m["lo"], "mid": m["mid"], "hi": m["hi"],
                      "t_hi_lo": stats.ttest_ind(s.ex[q=="hi"], s.ex[q=="lo"], equal_var=False).statistic,
                      "rho": rho, "p": p, "n": len(s),
                      "hi_t": stats.ttest_1samp(s.ex[q=="hi"], 0).statistic}
        out[f"ra_terciles_h{hz}"] = pd.DataFrame(res).T
    # stretch by window halves for h5: sign stability of dist50 and vol20 hi tercile
    g = d[d.i % 5 == 0].dropna(subset=["fwd5"])
    drift = g.groupby("coin")["fwd5"].mean()
    ra = g[g.ra].copy(); ra["ex"] = ra["fwd5"] - ra["coin"].map(drift)
    for x in ["dist50", "vol20", "zstretch"]:
        s = ra.dropna(subset=[x]).copy()
        s["hi"] = pd.qcut(s[x].rank(method="first"), 3, labels=False) == 2
        out[f"{x}_hi_minus_rest_by_coin_h5"] = s.groupby("coin").apply(
            lambda z: pd.Series({"hi": z.ex[z.hi].mean(), "rest": z.ex[~z.hi].mean(), "n_hi": z.hi.sum()}))
    return out

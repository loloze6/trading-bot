def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H = 10
    # coin mean 10-bar return over all windows (grid)
    rows = []
    diag = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            up = (pd.Series(c).diff() > 0).astype(float)
            up[pd.Series(c).diff().isna()] = np.nan
            upshare = up.rolling(20, min_periods=20).mean().values
            ret20 = pd.Series(c).pct_change(20).values
            vol20 = pd.Series(c).pct_change().rolling(20).std().values
            diag.append({"coin": coin, "win": w, "n": n,
                         "fc_neg": int((df["forecast"] < 0).sum()),
                         "fc_nonzero": int((df["forecast"] != 0).sum()),
                         "alloc_nz": int((df["postRebalance_current_allocation"].abs() > 1e-9).sum()),
                         "fallcalm": int(((df["regime_trend"] == "falling") & (df["regime_agitation"] == "calm")).sum()),
                         "slot_unknown": int((df["regime"] == "unknown").sum())})
            for t in range(0, n - H, H):
                rows.append({"coin": coin, "win": w, "t": t,
                             "day": str(df["timestamp"].iloc[t])[:10],
                             "year": str(df["timestamp"].iloc[t])[:4],
                             "trend": df["regime_trend"].iloc[t], "agit": df["regime_agitation"].iloc[t],
                             "upshare": upshare[t], "ret20": ret20[t], "vol20": vol20[t],
                             "fwd": c[t + H] / c[t] - 1})
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby("coin")["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d["reg"] = d["trend"] + " " + d["agit"]
    out["diag_counts"] = pd.DataFrame(diag).groupby("coin")[["n", "fc_neg", "fc_nonzero", "alloc_nz", "fallcalm", "slot_unknown"]].sum()
    out["regime_slot_values"] = pd.concat([df["regime"] for wins in bars.values() for df in wins.values()]).value_counts()
    dd = d.dropna(subset=["upshare"])
    dd = dd.copy()
    dd["downshare"] = 1 - dd["upshare"]

    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10:
            return pd.Series({"n": len(g)})
        r = stats.linregress(g[x], g["ex"])
        return pd.Series({"n": len(g), "slope": r.slope, "t": r.slope / r.stderr if r.stderr else np.nan,
                          "mean_ex": g["ex"].mean(), "t_mean": g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g)))})
    out["downshare_slope_by_regime"] = dd.groupby("reg").apply(lambda g: slope(g, "downshare"))
    out["ret20_slope_by_regime"] = dd.groupby("reg").apply(lambda g: slope(g, "ret20"))
    fc = dd[dd["reg"] == "falling calm"].copy()
    fc["q"] = pd.qcut(fc["downshare"].rank(method="first"), 4, labels=False)
    out["fallcalm_downshare_quart"] = fc.groupby("q").agg(n=("ex", "size"), ds=("downshare", "mean"), mean_ex=("ex", "mean"), mean_fwd=("fwd", "mean"))
    fc["q2"] = pd.qcut(fc["ret20"].rank(method="first"), 4, labels=False)
    out["fallcalm_ret20_quart"] = fc.groupby("q2").agg(n=("ex", "size"), r20=("ret20", "mean"), mean_ex=("ex", "mean"), mean_fwd=("fwd", "mean"))
    fa = dd[dd["reg"] == "falling agitated"].copy()
    fa["q2"] = pd.qcut(fa["ret20"].rank(method="first"), 4, labels=False)
    out["fallagit_ret20_quart"] = fa.groupby("q2").agg(n=("ex", "size"), r20=("ret20", "mean"), mean_ex=("ex", "mean"))
    out["fallcalm_by_year"] = fc.groupby("year").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    out["reg_mean_ex"] = dd.groupby("reg").agg(n=("ex", "size"), mean_ex=("ex", "mean"), sd=("ex", "std"))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            nxt = c.shift(-1) / c - 1
            allret.append(pd.DataFrame({"coin": coin, "r": nxt}).dropna())
            sd = r1.rolling(20, min_periods=10).std()
            o, h, l = b["open"].astype(float), b["high"].astype(float), b["low"].astype(float)
            rng = (h - l)
            shadow = (np.minimum(o, c) - l) / c / sd
            clv = (c - l) / rng.replace(0, np.nan)
            f5 = c.shift(-5) / c - 1
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "inreg": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
                "nxt": nxt, "f5": f5, "shadow": shadow, "clv": clv,
                "r1": r1 / sd, "r5": (c / c.shift(5) - 1), "r10": (c / c.shift(10) - 1),
                "r20": (c / c.shift(20) - 1), "rngsd": rng / c / sd,
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    A = pd.concat(allret)
    cm = A.groupby("coin")["r"].mean()
    D["cmean"] = D["coin"].map(cm)
    R = D[D["inreg"]].dropna(subset=["nxt"]).copy()
    R["contrib"] = R["alloc"] * R["nxt"]
    R["drift"] = R["alloc"] * R["cmean"]
    out["regime coin-days, mean alloc, mean contrib bps, mean drift bps"] = pd.Series({
        "n": len(R), "alloc": R["alloc"].mean(), "contrib_bps": R["contrib"].mean() * 1e4,
        "drift_bps": R["drift"].mean() * 1e4, "coin_next_ret_bps": R["nxt"].mean() * 1e4,
        "t_contrib": stats.ttest_1samp(R["contrib"], 0).statistic})
    out["by coin"] = R.groupby("coin").agg(n=("nxt", "size"), sum_contrib=("contrib", "sum"),
        mean_nxt_bps=("nxt", lambda x: x.mean() * 1e4), allmean_bps=("cmean", lambda x: x.mean() * 1e4))
    out["by window"] = R.groupby("win").agg(n=("nxt", "size"), sum_contrib=("contrib", "sum"), mean_nxt_bps=("nxt", lambda x: x.mean() * 1e4))
    out["by year"] = R.groupby("year").agg(n=("nxt", "size"), sum_contrib=("contrib", "sum"))
    s = R["contrib"].sort_values(ascending=False)
    out["top days share of total contrib"] = pd.Series({"total": s.sum(), "top5": s.head(5).sum(), "top10": s.head(10).sum(), "top20": s.head(20).sum(), "bottom10": s.tail(10).sum()})
    # feature relations with 5d forward return, grid
    G = R[(R["pos"] % 5 == 0)].dropna(subset=["f5"]).copy()
    G["ex5"] = G["f5"] - G["coin"].map(cm) * 5
    res = {}
    for f in ["shadow", "clv", "r1", "r5", "r10", "r20", "rngsd", "fc"]:
        g = G.dropna(subset=[f])
        if len(g) > 20:
            lr = stats.linregress(g[f], g["ex5"])
            res[f] = {"n": len(g), "slope": lr.slope, "t": lr.slope / lr.stderr, "rho": stats.spearmanr(g[f], g["ex5"]).correlation}
    out["grid 5d excess vs features (in regime)"] = pd.DataFrame(res).T
    # overlapping quintiles for shadow, r5, r20 (descriptive)
    O = R.dropna(subset=["f5"]).copy()
    O["ex5"] = O["f5"] - O["coin"].map(cm) * 5
    for f in ["shadow", "r5", "r20", "r1"]:
        g = O.dropna(subset=[f]).copy()
        g["q"] = pd.qcut(g[f], 5, labels=False, duplicates="drop")
        out[f"quintiles {f} (overlap) mean ex5 %"] = g.groupby("q").agg(n=("ex5", "size"), fmean=(f, "mean"), ex5=("ex5", lambda x: x.mean() * 100))
    return out

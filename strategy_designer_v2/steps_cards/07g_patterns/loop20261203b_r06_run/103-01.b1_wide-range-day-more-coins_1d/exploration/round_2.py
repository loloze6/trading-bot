def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    allb = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["r1"] = c / c.shift(1) - 1
            b["vol20"] = b["r1"].rolling(20, min_periods=10).std()
            b["vol90"] = b["r1"].rolling(90, min_periods=40).std()
            b["vratio"] = b["vol20"] / b["vol90"]
            b["r5p"] = c / c.shift(5) - 1
            b["r5z"] = b["r5p"] / (b["vol20"] * np.sqrt(5))
            b["r10p"] = c / c.shift(10) - 1
            b["fwd"] = c.shift(-H) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            allb.append(b)
    A = pd.concat(allb, ignore_index=True)
    A = A[A["fwd"].notna()]
    # holding mean per coin on the official grid (offset 0)
    g0 = A[A["pos"] % H == 0]
    hm = g0.groupby("coin")["fwd"].mean()
    A["ex"] = A["fwd"] - A["coin"].map(hm)
    out = {}
    rows = []
    for off in range(H):
        R = A[(A["pos"] % H == off) & A["inreg"]]
        for f in ["vol20", "vratio", "r5p", "r5z", "r10p"]:
            d = R[[f, "ex"]].dropna()
            sl = stats.linregress(d[f], d["ex"])
            rho, p = stats.spearmanr(d[f], d["ex"])
            rows.append({"off": off, "feat": f, "n": len(d), "ols_t": sl.slope / sl.stderr, "spear": rho})
    out["offsets"] = pd.DataFrame(rows).pivot(index="feat", columns="off", values="ols_t")
    R0 = A[(A["pos"] % H == 0) & A["inreg"]].copy()
    # vol20 within coin rank (relative to coin's own in-regime level)
    for f in ["vol20", "vratio", "r5z"]:
        d = R0[[f, "ex", "coin", "yr", "win"]].dropna().copy()
        d["q"] = pd.qcut(d[f], 3, labels=False)
        out[f"{f}_tercile_by_coin"] = d.groupby(["coin", "q"])["ex"].mean().unstack()
        out[f"{f}_tercile_by_year"] = d.groupby(["yr", "q"])["ex"].mean().unstack()
        t = d.groupby("q")["ex"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        out[f"{f}_terciles"] = t
    # book's largest days: what preceded
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; D.append(d)
    D = pd.concat(D)
    D = D[D["book_return"].notna() & (D["book_return"] != 0)]
    out["book_active_days"] = len(D)
    q = D["book_return"].quantile([0.05, 0.95])
    out["book_tail_share"] = pd.Series({
        "sum_all": D["book_return"].sum(),
        "sum_top5pct": D.loc[D["book_return"] >= q[0.95], "book_return"].sum(),
        "sum_bot5pct": D.loc[D["book_return"] <= q[0.05], "book_return"].sum()})
    out["book_by_coin"] = D.groupby("coin")["book_return"].agg(["count", "mean"])
    return out

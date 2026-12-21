def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(30).std()
            z = (c / c.shift(2) - 1) / (vol * np.sqrt(2))
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "z": z, "r1": r1, "vol": vol,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                              "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                              "alloc": b["postRebalance_current_allocation"]})
            for h in (3, 5, 10):
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    def summarize(h, sub_mask_fn, label):
        g = df[df["pos"] % h == 0].copy()
        mean_h = g.groupby("coin")[f"f{h}"].transform("mean")
        g["ex"] = g[f"f{h}"] - mean_h
        g = g.dropna(subset=["z", "ex"])
        g = g[sub_mask_fn(g)]
        g["zb"] = pd.cut(g["z"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
        t = g.groupby("zb", observed=True)["ex"].agg(["count", "mean",
            lambda x: x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan])
        t.columns = ["n", "mean_excess", "t"]
        # slope with day clustering
        if len(g) > 10:
            X = g["z"].values - g["z"].mean(); Y = g["ex"].values
            beta = (X * Y).sum() / (X * X).sum()
            res = Y - Y.mean() - beta * X
            sc = pd.Series(X * res).groupby(g["day"].values).sum()
            se = np.sqrt((sc ** 2).sum()) / (X * X).sum()
            t.loc["slope", :] = [len(g), beta, beta / se]
        out[label] = t
    regs = df["reg"].unique()
    for h in (3, 10):
        summarize(h, lambda g: g["reg"] == "choppy agitated", f"chopagit h{h}")
        summarize(h, lambda g: g["reg"] != "choppy agitated", f"other regimes h{h}")
    for r in ["rising calm", "rising agitated", "falling calm", "falling agitated", "choppy calm"]:
        summarize(5, lambda g, r=r: g["reg"] == r, f"{r} h5")
    out["regime days"] = df["reg"].value_counts()
    # book
    dl = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            dd = d.copy(); dd["coin"] = coin; dd["win"] = w; dl.append(dd)
    D = pd.concat(dl, ignore_index=True)
    bk = D.groupby(["win", "day"])["book_return"].mean().dropna()
    bk = bk[bk != 0]
    out["book nonzero days by window"] = bk.groupby(level=0).agg(["count", "mean", "std"])
    # by weekday on chop agit, 1-day forward
    ca = df[df["reg"] == "choppy agitated"].copy()
    ca["f1"] = ca.groupby(["coin", "win"])["r1"].shift(-1)
    out["chopagit next-day by weekday"] = ca.groupby("wd")["f1"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    # by year, choppy agitated 10d after big rise vs fall
    return out

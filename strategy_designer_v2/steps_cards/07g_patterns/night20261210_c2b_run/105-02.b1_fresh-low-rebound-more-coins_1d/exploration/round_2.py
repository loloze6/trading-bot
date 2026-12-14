def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []; allfwd = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); ret = c.pct_change()
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["pos"] = np.arange(len(b))
            b["dsl"] = c.rolling(30, min_periods=30).apply(lambda x: 29 - int(np.argmin(x)), raw=True)
            b["vol20"] = ret.rolling(20, min_periods=20).std()
            b["r1z"] = ret / b["vol20"]
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cloc"] = (b["close"] - b["low"]) / rng
            b["fromlow"] = c / c.rolling(30, min_periods=30).min() - 1
            b["downrun"] = (ret < 0).astype(int).groupby(((ret < 0).astype(int) == 0).cumsum()).cumsum()
            g0 = b.iloc[::H]; g0 = g0[g0["fwd"].notna()]
            allfwd.setdefault(coin, []).extend(g0["fwd"].tolist())
            b = b[(b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")].copy()
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    df = pd.concat(rows)
    mu = {k: np.mean(v) for k, v in allfwd.items()}; sd = {k: np.std(v, ddof=1) for k, v in allfwd.items()}
    df["ex"] = df["fwd"] - df["coin"].map(mu); df["exz"] = df["ex"] / df["coin"].map(sd)
    feats = ["dsl", "vol20", "r1z", "cloc", "fromlow", "downrun"]
    res = []
    for off in range(H):
        g = df[(df["pos"] % H) == off]
        for f in feats:
            d = g[[f, "exz"]].dropna()
            if len(d) < 20: continue
            sl = stats.linregress(d[f], d["exz"])
            res.append([off, f, len(d), round(sl.slope / sl.stderr, 2)])
    r = pd.DataFrame(res, columns=["offset", "f", "n", "slope_t"])
    out = {"by_offset": r.pivot(index="f", columns="offset", values="slope_t"),
           "n_by_offset": r.groupby("offset")["n"].max()}
    # next-day return vs features on all regime coin-days
    rr = []
    for f in feats:
        d = df[[f, "fwd1"]].dropna()
        sl = stats.linregress(d[f], d["fwd1"])
        rr.append([f, len(d), round(sl.slope / sl.stderr, 2)])
    out["nextday_all_days"] = pd.DataFrame(rr, columns=["f", "n", "slope_t"])
    # dsl buckets, all regime days, 5d excess (overlapping, descriptive only)
    d = df[["dsl", "ex"]].dropna()
    out["dsl_buckets_overlap"] = d.groupby(pd.cut(d["dsl"], [-1, 0, 2, 6, 14, 29]))["ex"].agg(["count", "mean"]).round(4)
    return out

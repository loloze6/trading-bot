def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        # coin mean daily return over all windows
        allr = []
        for w, df in ws.items():
            r = df["close"].shift(-1) / df["close"] - 1
            allr.append(r.dropna())
        mu1 = pd.concat(allr).mean()
        for w, df in ws.items():
            d = df.copy().reset_index(drop=True)
            d["coin"] = coin; d["win"] = w
            d["year"] = pd.to_datetime(d["timestamp"]).dt.year
            d["r1"] = d["close"].shift(-1) / d["close"] - 1
            for h in (3, 5, 10, 20):
                d[f"r{h}"] = d["close"].shift(-h) / d["close"] - 1
            up = (d["close"] > d["close"].shift(1)).astype(float)
            up[d["close"].shift(1).isna()] = np.nan
            d["share20"] = up.rolling(20).mean()
            d["ret20"] = d["close"] / d["close"].shift(20) - 1
            lr = np.log(d["close"]).diff()
            d["vol20"] = lr.rolling(20).std()
            d["pos"] = d["postRebalance_current_allocation"].fillna(0)
            d["mu1"] = mu1
            d["pos_i"] = np.arange(len(d))
            d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    R = A[A["inreg"] & A["r1"].notna()].copy()
    R["gain"] = R["pos"] * R["r1"]
    R["mkt"] = R["pos"] * R["mu1"]
    R["timing"] = R["gain"] - R["mkt"]
    out = {}
    # daily book on regime days
    R["day"] = pd.to_datetime(R["timestamp"]).dt.floor("D")
    daily = R.groupby(["win", "day"])[["gain", "mkt", "timing", "r1"]].mean()
    out["book daily mean bps: gain, market part, timing, hold"] = (daily.mean() * 1e4).round(2)
    out["timing t (daily)"] = float(daily["timing"].mean() / (daily["timing"].std() / np.sqrt(len(daily))))
    out["n days"] = len(daily)
    # by coin
    bc = R.groupby("coin").agg(n=("gain", "size"), gain_sum=("gain", "sum"), mkt_sum=("mkt", "sum"),
                                timing_sum=("timing", "sum"), meanpos=("pos", "mean"), hold_bps=("r1", "mean"))
    bc["hold_bps"] *= 1e4
    out["by coin"] = bc.round(3)
    by = R.groupby("year").agg(n=("gain", "size"), gain_sum=("gain", "sum"), mkt_sum=("mkt", "sum"),
                               timing_sum=("timing", "sum"), hold_bps=("r1", "mean"))
    by["hold_bps"] *= 1e4
    out["by year"] = by.round(3)
    # top contribution concentration
    g = R["gain"].sort_values(ascending=False)
    out["share of total gain from top 20 coin-days"] = float(g.head(20).sum() / g.sum())
    # grid cases in regime: forward return by share20 bucket, for several horizons
    res = []
    for h in (1, 3, 5, 10, 20):
        G = A[(A["pos_i"] % h == 0) & A["inreg"] & A[f"r{h}"].notna() & A["share20"].notna()].copy()
        mu = A[(A["pos_i"] % h == 0) & A[f"r{h}"].notna()].groupby("coin")[f"r{h}"].mean()
        G["ex"] = G[f"r{h}"] - G["coin"].map(mu)
        s = stats.linregress(G["share20"], G["ex"])
        s2 = stats.linregress(G["ret20"].fillna(0), G["ex"])
        # partial: share controlling ret20
        X = np.column_stack([np.ones(len(G)), G["share20"], G["ret20"].fillna(0)])
        b, *_ = np.linalg.lstsq(X, G["ex"].values, rcond=None)
        e = G["ex"].values - X @ b
        cov = np.linalg.inv(X.T @ X) * (e @ e) / (len(G) - 3)
        res.append(dict(h=h, n=len(G), slope_share_t=s.slope / s.stderr, slope_ret20_t=s2.slope / s2.stderr,
                        partial_share_t=b[1] / np.sqrt(cov[1, 1]), partial_ret20_t=b[2] / np.sqrt(cov[2, 2]),
                        mean_ex_pct=G["ex"].mean() * 100))
    out["horizon scan (in regime grid)"] = pd.DataFrame(res).round(3)
    # 10-day grid by share bucket
    G = A[(A["pos_i"] % 10 == 0) & A["inreg"] & A["r10"].notna() & A["share20"].notna()].copy()
    mu = A[(A["pos_i"] % 10 == 0) & A["r10"].notna()].groupby("coin")["r10"].mean()
    G["ex"] = G["r10"] - G["coin"].map(mu)
    G["sb"] = pd.cut(G["share20"], [0, .45, .5, .55, .6, 1.0])
    out["10d excess by share20 bucket"] = G.groupby("sb", observed=True)["ex"].agg(["size", "mean", "std"]).round(4)
    G["rb"] = pd.qcut(G["ret20"], 4)
    out["10d excess by ret20 quartile"] = G.groupby("rb", observed=True)["ex"].agg(["size", "mean"]).round(4)
    G["vb"] = pd.qcut(G["vol20"], 3)
    out["10d excess by vol20 tercile"] = G.groupby("vb", observed=True)["ex"].agg(["size", "mean"]).round(4)
    # book gain by in-position vs share bucket (daily)
    R["sb"] = pd.cut(R["share20"], [0, .5, .55, .6, .65, 1.0])
    out["book gain by share20 bucket"] = R.groupby("sb", observed=True).agg(n=("gain", "size"), gain_sum=("gain", "sum"),
                                                                           timing_sum=("timing", "sum"), meanpos=("pos", "mean"),
                                                                           r1_bps=("r1", "mean")).round(3)
    return out

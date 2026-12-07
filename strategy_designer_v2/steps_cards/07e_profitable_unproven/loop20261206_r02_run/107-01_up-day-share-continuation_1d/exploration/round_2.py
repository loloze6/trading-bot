def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            d = df.copy().reset_index(drop=True)
            d["coin"] = coin; d["win"] = w
            d["year"] = pd.to_datetime(d["timestamp"]).dt.year
            d["r1"] = d["close"].shift(-1) / d["close"] - 1
            for h in (5, 10):
                d[f"r{h}"] = d["close"].shift(-h) / d["close"] - 1
            up = (d["close"] > d["close"].shift(1)).astype(float)
            up[d["close"].shift(1).isna()] = np.nan
            d["share20"] = up.rolling(20).mean()
            d["share_z"] = (d["share20"] - d["share20"].rolling(60, min_periods=20).mean()) / d["share20"].rolling(60, min_periods=20).std()
            d["ret20"] = d["close"] / d["close"].shift(20) - 1
            d["ret60"] = d["close"] / d["close"].shift(60) - 1
            lr = np.log(d["close"]).diff()
            d["vol20"] = lr.rolling(20).std()
            d["vol60"] = lr.rolling(60).std()
            d["sret20"] = np.log(d["close"] / d["close"].shift(20)) / (d["vol60"] * np.sqrt(20))
            d["sret60"] = np.log(d["close"] / d["close"].shift(60)) / (d["vol60"] * np.sqrt(60))
            d["volratio"] = d["vol20"] / d["vol60"]
            d["fc"] = d["forecast"].fillna(0)
            d["pos"] = d["postRebalance_current_allocation"].fillna(0)
            d["pos_i"] = np.arange(len(d))
            d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in (5, 10):
        mu = A[(A["pos_i"] % h == 0) & A[f"r{h}"].notna()].groupby("coin")[f"r{h}"].mean()
        G = A[(A["pos_i"] % h == 0) & A["inreg"] & A[f"r{h}"].notna()].copy()
        G["ex"] = G[f"r{h}"] - G["coin"].map(mu)
        for v in ("fc", "share20", "share_z", "ret20", "sret20", "ret60", "sret60", "vol20", "volratio"):
            g = G[[v, "ex", "coin"]].dropna()
            s = stats.linregress(g[v], g["ex"])
            g2 = g[~g["coin"].isin(["BTCUSD", "ETHUSD"])]
            s2 = stats.linregress(g2[v], g2["ex"]) if len(g2) > 10 else None
            res.append(dict(h=h, var=v, n=len(g), t=s.slope / s.stderr,
                            t_exBTCETH=(s2.slope / s2.stderr) if s2 else np.nan, n_ex=len(g2)))
    out["single-variable t on excess (in-regime grid)"] = pd.DataFrame(res).round(2)
    # 10d grid: sret20 terciles, and by year sign
    mu = A[(A["pos_i"] % 10 == 0) & A["r10"].notna()].groupby("coin")["r10"].mean()
    G = A[(A["pos_i"] % 10 == 0) & A["inreg"] & A["r10"].notna()].copy()
    G["ex"] = G["r10"] - G["coin"].map(mu)
    g = G.dropna(subset=["sret20"]).copy()
    g["b"] = pd.qcut(g["sret20"], 3)
    out["10d excess by vol-scaled 20d rise tercile"] = g.groupby("b", observed=True)["ex"].agg(["size", "mean"]).round(4)
    g["b60"] = pd.qcut(g["sret60"], 3)
    out["10d excess by vol-scaled 60d rise tercile"] = g.groupby("b60", observed=True)["ex"].agg(["size", "mean"]).round(4)
    g["hi"] = g["sret20"] > g["sret20"].median()
    out["10d excess high minus low sret20, by year"] = g.groupby(["year", "hi"])["ex"].mean().unstack().round(4)
    # daily book: correlation of position with variables; timing by sret20 tercile
    R = A[A["inreg"] & A["r1"].notna()].copy()
    mu1 = A[A["r1"].notna()].groupby("coin")["r1"].mean()
    R["timing"] = R["pos"] * (R["r1"] - R["coin"].map(mu1))
    out["corr of position with"] = R[["pos"]].join(R[["share20", "share_z", "sret20", "ret20", "vol20", "volratio"]]).corr()["pos"].round(3)
    R["b"] = pd.qcut(R["sret20"], 3)
    out["book timing by sret20 tercile (daily coin-days)"] = R.groupby("b", observed=True).agg(n=("timing", "size"),
        timing_sum=("timing", "sum"), meanpos=("pos", "mean"), r1_bps=("r1", lambda x: x.mean() * 1e4)).round(3)
    # 1-day excess regression on sret20 among coin-days (daily, coin-day level), t
    s = stats.linregress(R["sret20"].fillna(0), R["r1"] - R["coin"].map(mu1))
    out["coin-day 1d excess on sret20 t (overlapping, info)"] = float(s.slope / s.stderr)
    return out

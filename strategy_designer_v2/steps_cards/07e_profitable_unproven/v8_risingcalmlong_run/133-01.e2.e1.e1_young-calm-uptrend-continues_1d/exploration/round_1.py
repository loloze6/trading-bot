def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["inrc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            # age in rising calm within window
            age = np.zeros(len(b)); a = 0
            for i, f in enumerate(b["inrc"].values):
                a = a + 1 if f else 0
                age[i] = a
            b["age"] = age
            # brief theme: up-volume share over last 10 and 20 days
            up = (b["close"] > b["close"].shift(1)).astype(float)
            for n in (10, 20):
                uv = (b["volume"] * up).rolling(n).sum()
                tv = b["volume"].rolling(n).sum()
                b[f"upvs{n}"] = uv / tv
                b[f"pr{n}"] = b["close"] / b["close"].shift(n) - 1
            for h in (1, 3, 5, 10, 20):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    mu = B.groupby("coin")["ret1"].mean()
    B["mu"] = B["coin"].map(mu)
    R = B[B["inrc"] & B["ret1"].notna()].copy()
    R["gain"] = R["pos"] * R["ret1"]
    R["drift"] = R["pos"] * R["mu"]
    R["timing"] = R["gain"] - R["drift"]
    out["regime coin-days, share in position, mean pos"] = pd.Series({
        "coin_days": len(R), "share_in_pos": (R["pos"] > 0).mean(), "mean_pos": R["pos"].mean(),
        "mean_gain_bps": R["gain"].mean() * 1e4, "drift_bps": R["drift"].mean() * 1e4,
        "timing_bps": R["timing"].mean() * 1e4,
        "hold_mean_bps": R["ret1"].mean() * 1e4})
    g = R.groupby("coin").agg(n=("gain", "size"), gain_sum=("gain", "sum"), drift_sum=("drift", "sum"),
                              hold_mean_bps=("ret1", lambda x: x.mean() * 1e4), inpos=("pos", lambda x: (x > 0).mean()))
    out["by coin"] = g
    out["by window"] = R.groupby("win").agg(n=("gain", "size"), gain_sum=("gain", "sum"), drift_sum=("drift", "sum"),
                                           hold_sum=("ret1", "sum"))
    out["by year"] = R.groupby("year").agg(n=("gain", "size"), gain_sum=("gain", "sum"), drift_sum=("drift", "sum"),
                                          hold_mean_bps=("ret1", lambda x: x.mean() * 1e4))
    s = R["gain"].sort_values(ascending=False)
    tot = s.sum()
    out["concentration"] = pd.Series({"total": tot, "top10_share": s.head(10).sum() / tot,
                                      "top20_share": s.head(20).sum() / tot, "top50_share": s.head(50).sum() / tot})
    # age buckets vs forward returns (all rising calm days, non-overlapping grid of 10)
    R["ageb"] = pd.cut(R["age"], [0, 14, 34, 60, 100, 400])
    G = R[R["i"] % 10 == 0]
    res = {}
    for h in (1, 3, 5, 10, 20):
        res[f"f{h}"] = G.groupby("ageb")[f"f{h}"].mean() * 100
    res["n"] = G.groupby("ageb")["f10"].count()
    out["age bucket fwd % (grid10)"] = pd.DataFrame(res)
    out["gain by age bucket (all days)"] = R.groupby("ageb").agg(n=("gain", "size"), gain_sum=("gain", "sum"),
                                                                 hold_mean_bps=("ret1", lambda x: x.mean() * 1e4),
                                                                 pos=("pos", "mean"))
    # brief theme: upvol share quintile vs fwd 10 on grid
    for n in (10, 20):
        x = G.dropna(subset=[f"upvs{n}", "f10"]).copy()
        x["q"] = pd.qcut(x[f"upvs{n}"], 4, labels=False)
        out[f"upvol{n} quartile fwd%"] = x.groupby("q").agg(n=("f10", "size"), f5=("f5", lambda v: v.mean() * 100),
                                                            f10=("f10", lambda v: v.mean() * 100),
                                                            pr=(f"pr{n}", lambda v: v.mean() * 100))
        sl = stats.linregress(x[f"upvs{n}"], x["f10"])
        out[f"upvol{n} slope f10"] = f"slope {sl.slope:.4f} t {sl.slope / sl.stderr:.2f} n {len(x)}"
    # past return quartile in regime
    x = G.dropna(subset=["pr20", "f10"]).copy()
    x["q"] = pd.qcut(x["pr20"], 4, labels=False)
    out["pr20 quartile fwd10%"] = x.groupby("q")["f10"].agg(["size", "mean"])
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["gain"] = b["pos"] * b["ret1"]
            b["r1"] = b["close"].pct_change()
            b["vratio"] = b["r1"].rolling(5).std() / b["r1"].rolling(20).std()
            b["ma200"] = b["close"].rolling(200, min_periods=200).mean()
            below = (b["close"] < b["ma200"]).astype(int)
            grp = (below != below.shift()).cumsum()
            b["below_run"] = below.groupby(grp).cumsum()
            b["reg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["w"] = w; b["i"] = np.arange(len(b))
            rows.append(b)
    a = pd.concat(rows, ignore_index=True)
    drift = a.groupby("coin")["ret1"].mean()
    a["drift"] = a["coin"].map(drift)
    r = a[a["reg"] & a["ret1"].notna()].copy().sort_values(["coin", "w", "i"])
    r["newp"] = (r.groupby(["coin", "w"])["i"].diff() != 1)
    r["pid"] = r["newp"].cumsum()
    r["age"] = r.groupby("pid").cumcount()
    out = {}
    out["regime periods per coin"] = r.groupby("coin")["pid"].nunique()
    out["period lengths"] = r.groupby("pid")["age"].max().describe()
    res = {}
    for f in ["age", "below_run", "vratio"]:
        for h in (1, 3, 5, 10):
            x = r[r["i"] % h == 0].dropna(subset=[f, f"f{h}"]).copy()
            x["ex"] = x[f"f{h}"] - x["drift"] * h
            q = pd.qcut(x[f].rank(method="first"), 3, labels=False)
            m = x.groupby(q)["ex"].mean()
            t = stats.ttest_ind(x.loc[q == 2, "ex"], x.loc[q == 0, "ex"], equal_var=False).statistic
            # slope t with day-clustered means
            d = x.groupby("timestamp").agg(f=(f, "mean"), ex=("ex", "mean"))
            sl = stats.linregress(d["f"], d["ex"])
            res[f"{f}|h{h}"] = {"low3_bps": m.iloc[0]*1e4, "mid_bps": m.iloc[1]*1e4, "top3_bps": m.iloc[2]*1e4,
                                "t_top-low": t, "slope_t_days": sl.slope / sl.stderr, "days": len(d), "periods": x["pid"].nunique()}
    out["terciles excess fwd"] = pd.DataFrame(res).T.round(3)
    # age effect per coin and per window on h5 grid
    x = r[r["i"] % 5 == 0].dropna(subset=["f5"]).copy()
    x["ex"] = x["f5"] - x["drift"] * 5
    x["old"] = x["age"] >= 20
    out["age>=20 vs <20 by coin (h5 excess bps)"] = x.groupby(["coin", "old"])["ex"].agg(["mean", "size"]).unstack().round(4)
    out["age>=20 vs <20 by window (h5 excess)"] = x.groupby(["w", "old"])["ex"].mean().unstack().round(4)
    # per-period: correlation of age with daily return inside period, count positive
    pc = r.groupby("pid").apply(lambda d: d["age"].corr(d["ret1"]) if len(d) > 10 else np.nan).dropna()
    out["per-period corr(age, ret1): mean, n, share>0"] = f"{pc.mean():.3f}, {len(pc)}, {(pc>0).mean():.2f}"
    return out

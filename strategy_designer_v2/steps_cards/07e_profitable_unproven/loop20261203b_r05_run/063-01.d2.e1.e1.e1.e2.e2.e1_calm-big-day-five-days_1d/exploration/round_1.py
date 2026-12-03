def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["pv_next"] = b["postRebalance_total_value"].shift(-1)
            b["book1"] = b["total_portfolio_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            prev = b["close"].shift(1)
            dr = b["close"] / prev - 1
            sd = dr.rolling(20).std()
            b["z"] = dr / sd
            for h in [1, 2, 3, 5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos_idx"] = np.arange(len(b))
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    # drift over all windows per coin
    drift1 = df.groupby("coin")["ret1"].mean()
    reg = df[df["inreg"] & df["ret1"].notna()].copy()
    reg["d1"] = reg["coin"].map(drift1)
    reg["gain"] = reg["pos"] * reg["ret1"]
    reg["mkt"] = reg["pos"] * reg["d1"]
    reg["timing"] = reg["gain"] - reg["mkt"]
    # daily book on regime days
    day = reg.groupby("timestamp").agg(gain=("gain", "mean"), mkt=("mkt", "mean"), hold=("ret1", "mean"), timing=("timing", "mean"))
    def tt(x):
        x = x.dropna(); return pd.Series({"mean_bps": x.mean() * 1e4, "t": x.mean() / x.std() * np.sqrt(len(x)), "n": len(x)})
    out["book_decomp"] = pd.DataFrame({k: tt(day[k]) for k in ["gain", "mkt", "timing", "hold"]}).T
    out["by_coin"] = reg.groupby("coin").agg(days=("gain", "size"), gain_bps=("gain", lambda x: x.mean() * 1e4), hold_bps=("ret1", lambda x: x.mean() * 1e4), mkt_bps=("mkt", lambda x: x.mean() * 1e4), meanpos=("pos", "mean"))
    out["by_year"] = reg.groupby("year").agg(days=("gain", "size"), gain_bps=("gain", lambda x: x.mean() * 1e4), hold_bps=("ret1", lambda x: x.mean() * 1e4), timing_bps=("timing", lambda x: x.mean() * 1e4))
    out["by_window_sum_gain"] = reg.groupby("win").agg(days=("gain", "size"), gain_sum=("gain", "sum"), hold_mean_bps=("ret1", lambda x: x.mean() * 1e4))
    # horizons: z on up days inside regime vs all regime days, non-overlapping grid per h
    res = []
    for h in [1, 2, 3, 5, 10, 20]:
        g = df[(df["pos_idx"] % h == 0)]
        dr = df[df["pos_idx"] % h == 0].groupby("coin")[f"f{h}"].mean()
        g = g[g["inreg"] & g[f"f{h}"].notna() & g["z"].notna()].copy()
        g["u"] = g[f"f{h}"] - g["coin"].map(dr)
        for name, sub in [("all_reg", g), ("up_z>0", g[g["z"] > 0]), ("z>1", g[g["z"] > 1]), ("down_z<0", g[g["z"] < 0]), ("z<-1", g[g["z"] < -1])]:
            s = sub.groupby("timestamp")["u"].sum()
            n = sub.groupby("timestamp")["u"].size()
            m = sub["u"].mean()
            se = np.sqrt(((s - n * m) ** 2).sum()) / len(sub) if len(sub) > 1 else np.nan
            res.append({"h": h, "grp": name, "n": len(sub), "unusual_pct": m * 100, "t": m / se if se else np.nan, "total_pct": sub[f"f{h}"].mean() * 100})
        sl = stats.linregress(g["z"], g["u"])
        res.append({"h": h, "grp": "slope_z_all", "n": len(g), "unusual_pct": sl.slope * 100, "t": sl.slope / sl.stderr})
    out["horizons"] = pd.DataFrame(res)
    # top-trade concentration
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin))
    tr = pd.concat(tr)
    p = tr["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5_sum": p.head(5).sum(), "top10_sum": p.head(10).sum(), "win_share": (p > 0).mean(), "median": p.median()})
    # gain by position quintile of z on the day before? gain by regime-period age
    return out

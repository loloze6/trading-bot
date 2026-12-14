def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            c, h, l, o = b["close"], b["high"], b["low"], b["open"]
            rng = (h - l).replace(0, np.nan)
            b["clv"] = (c - l) / rng
            b["dist"] = (c - (h + l) / 2) / c * 100
            b["body"] = (c - o) / rng
            b["r1"] = c.pct_change() * 100
            b["clv3"] = b["clv"].rolling(3).mean()
            b["upstreak"] = (b["clv"] > 0.5).astype(int).groupby((b["clv"] <= 0.5).cumsum()).cumsum()
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["f1"] = (c.shift(-1) / c - 1) * 100
            b["f2"] = (c.shift(-2) / c - 1) * 100
            b["gain"] = b["postRebalance_current_allocation"] * b["f1"]
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    d1 = df.groupby("coin")["f1"].mean()
    df["x1"] = df["f1"] - df["coin"].map(d1)
    g2 = df[df["pos"] % 2 == 0]; d2 = g2.groupby("coin")["f2"].mean()
    df["x2"] = df["f2"] - df["coin"].map(d2)
    df["reg"] = df["regime_trend"] + "_" + df["regime_agitation"]
    ca = df[df["reg"] == "choppy_agitated"].dropna(subset=["x1", "clv"])
    out = {}
    def agg(g, col="x1"):
        r = g[col].agg(["mean", "std", "count"]); r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"])); return r.round(3)
    # clv top quintile in every regime
    df2 = df.dropna(subset=["x1", "clv"]).copy()
    df2["clvq"] = df2.groupby("reg")["clv"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["clv_q4_by_regime"] = df2[df2["clvq"] == 4].groupby("reg").apply(agg)
    out["clv_q0_by_regime"] = df2[df2["clvq"] == 0].groupby("reg").apply(agg)
    # deciles of clv in ca
    ca = ca.assign(clvd=pd.qcut(ca["clv"], 10, labels=False))
    r = ca.groupby("clvd").apply(agg); r["clv_mean"] = ca.groupby("clvd")["clv"].mean().round(3)
    out["ca_clv_deciles_h1"] = r
    top = ca[ca["clv"] >= ca["clv"].quantile(0.8)]
    out["ca_clvtop_by_year"] = top.groupby("year").apply(agg)
    out["ca_clvtop_by_coin"] = top.groupby("coin").apply(agg)
    # interaction: clv top with r1 up vs down
    out["ca_clvtop_by_r1sign"] = top.groupby(top["r1"] > 0).apply(agg)
    out["ca_clvtop_by_body_half"] = top.groupby(top["body"] > top["body"].median()).apply(agg)
    # streak of high closes
    out["ca_by_upstreak"] = ca.groupby(ca["upstreak"].clip(upper=4)).apply(agg)
    # clv3 quintiles at h1 and h2 grid
    c3 = ca.dropna(subset=["clv3"]); c3 = c3.assign(q=pd.qcut(c3["clv3"], 5, labels=False))
    out["ca_clv3_h1"] = c3.groupby("q").apply(agg)
    c32 = c3[c3["pos"] % 2 == 0].dropna(subset=["x2"])
    out["ca_clv3_h2"] = c32.groupby("q").apply(lambda g: agg(g, "x2"))
    # correlation tests
    out["spearman_clv_x1"] = round(stats.spearmanr(ca["clv"], ca["x1"]).correlation, 4)
    out["spearman_clv3_x1"] = round(stats.spearmanr(c3["clv3"], c3["x1"]).correlation, 4)
    # book gain by dist quintile, held positions
    held = ca[ca["postRebalance_current_allocation"] < 0]
    held = held.assign(q=pd.qcut(held["dist"], 4, labels=False))
    out["book_gain_by_dist_q"] = held.groupby("q").agg(gain=("gain", "mean"), alloc=("postRebalance_current_allocation", "mean"), x1=("x1", "mean"), n=("gain", "count")).round(4)
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            tr.append(t)
    tr = pd.concat(tr)
    out["trades"] = tr.groupby("side").agg(n=("net_profit_loss_percent", "count"), gross=("profit_loss_percent", "mean"), net=("net_profit_loss_percent", "mean"), dur_h=("duration_minutes", lambda s: s.mean() / 60)).round(3)
    return out

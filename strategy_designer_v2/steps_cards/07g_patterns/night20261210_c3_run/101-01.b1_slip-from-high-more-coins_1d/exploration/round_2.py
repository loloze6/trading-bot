def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            f = pd.DataFrame(index=np.arange(n))
            f["coin"] = coin
            f["win"] = w
            f["pos"] = np.arange(n)
            f["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f["slip"] = ((c / c.rolling(20, min_periods=20).max() - 1) / sd30).values
            f["rise_low"] = ((c / c.rolling(20, min_periods=20).min() - 1) / sd30).values
            f["ret1"] = (r1 / sd30).values
            f["ret5"] = (c.pct_change(5) / (sd30 * np.sqrt(5))).values
            f["ret20"] = (c.pct_change(20) / (sd30 * np.sqrt(20))).values
            f["ret60"] = (c.pct_change(60) / (sd30 * np.sqrt(60))).values
            f["volr"] = (r1.rolling(10, min_periods=8).std() / r1.rolling(60, min_periods=30).std()).values
            rng = (b["high"] - b["low"]).astype(float)
            f["clv"] = ((c - b["low"]) / rng.replace(0, np.nan)).values
            f["wide"] = (rng / c / sd30).values
            v = b["volume"].astype(float)
            f["vol_rel"] = (v / v.rolling(30, min_periods=20).mean()).values
            f["upshare20"] = (r1.gt(0).astype(float).rolling(20, min_periods=20).mean()).values
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            f["fwd1"] = (c.shift(-1) / c - 1).values
            for h in (5, 10, 20):
                f[f"fwd{h}"] = (c.shift(-h) / c - 1).values
            f["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            f["fc"] = b["forecast"].astype(float).values
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    feats = ["slip", "rise_low", "ret1", "ret5", "ret20", "ret60", "volr", "clv", "wide", "vol_rel", "upshare20"]
    res = []
    for h in (5, 10, 20):
        g = df[(df["pos"] % h == 0)].dropna(subset=[f"fwd{h}"]).copy()
        drift = g.groupby("coin")[f"fwd{h}"].mean()
        g["ex"] = g[f"fwd{h}"] - g["coin"].map(drift)
        g = g[g["rc"]]
        for feat in feats:
            gg = g.dropna(subset=[feat, "ex"])
            if len(gg) < 30:
                continue
            rho, p = stats.spearmanr(gg[feat], gg["ex"])
            q = pd.qcut(gg[feat].rank(method="first"), 3, labels=False)
            m = gg.groupby(q)["ex"].mean()
            lo, hi = gg[q == 0]["ex"], gg[q == 2]["ex"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            res.append({"h": h, "feat": feat, "n": len(gg), "rho": round(rho, 3), "p": round(p, 4),
                        "ex_low3%": round(m.iloc[0] * 100, 2), "ex_mid3%": round(m.iloc[1] * 100, 2),
                        "ex_high3%": round(m.iloc[2] * 100, 2), "t_hi_minus_lo": round(t, 2)})
    out["features_vs_excess_rc"] = pd.DataFrame(res)
    s = []
    for h in (5, 10, 20):
        g = df[(df["pos"] % h == 0)].dropna(subset=[f"fwd{h}"]).copy()
        drift = g.groupby("coin")[f"fwd{h}"].mean()
        g["ex"] = g[f"fwd{h}"] - g["coin"].map(drift)
        gr = g[g["rc"]]
        s.append({"h": h, "n": len(gr), "mean_ex%": round(gr["ex"].mean() * 100, 2),
                  "t": round(gr["ex"].mean() / (gr["ex"].std() / np.sqrt(len(gr))), 2),
                  "mean_tot%": round(gr[f"fwd{h}"].mean() * 100, 2)})
    out["rc_excess_overall"] = pd.DataFrame(s)
    rc = df[df["rc"]].dropna(subset=["fwd1"])
    out["rc_fwd1_by_weekday"] = rc.groupby("wd")["fwd1"].agg(
        n="count", mean_pct=lambda x: x.mean() * 100, t=lambda x: x.mean() / (x.std() / np.sqrt(len(x)))).round(3)
    out["rc_fwd1_by_window"] = rc.groupby("win")["fwd1"].agg(
        n="count", mean_pct=lambda x: x.mean() * 100).round(3)
    # book gain per coin-day in regime: alloc * fwd1
    rc2 = rc.copy()
    rc2["gain"] = rc2["alloc"] * rc2["fwd1"]
    out["rc_book_gain_by_coin"] = rc2.groupby("coin").agg(n=("gain", "count"), gain_bps=("gain", lambda x: x.mean() * 1e4),
                                                       coin_bps=("fwd1", lambda x: x.mean() * 1e4), alloc=("alloc", "mean")).round(2)
    # tail: fwd1 after the largest daily moves in rc (1-day returns in sd units, quintile)
    rr = rc.dropna(subset=["ret1"]).copy()
    rr["q"] = pd.qcut(rr["ret1"].rank(method="first"), 5, labels=False)
    out["rc_fwd1_by_ret1_quintile"] = rr.groupby("q").agg(n=("fwd1", "count"), ret1=("ret1", "mean"),
                                                         fwd1_pct=("fwd1", lambda x: x.mean() * 100),
                                                         t=("fwd1", lambda x: x.mean() / (x.std() / np.sqrt(len(x))))).round(3)
    return out

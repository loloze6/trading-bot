def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({"coin": coin, "win": w})
            f["pos"] = np.arange(len(b))
            f["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f["slip"] = ((c / c.rolling(20, min_periods=20).max() - 1) / r1.rolling(30, min_periods=20).std()).values
            f["rise_low"] = ((c / c.rolling(20, min_periods=20).min() - 1) / r1.rolling(30, min_periods=20).std()).values
            f["ret5"] = (c.pct_change(5) / (r1.rolling(30, min_periods=20).std() * np.sqrt(5))).values
            f["ret20"] = (c.pct_change(20) / (r1.rolling(30, min_periods=20).std() * np.sqrt(20))).values
            f["volr"] = (r1.rolling(10, min_periods=8).std() / r1.rolling(60, min_periods=30).std()).values
            rng = (b["high"] - b["low"]).astype(float)
            f["clv"] = ((c - b["low"]) / rng.replace(0, np.nan)).values
            f["wide"] = (rng / c / r1.rolling(30, min_periods=20).std()).values
            f["vol_rel"] = (b["volume"] / b["volume"].rolling(30, min_periods=20).mean()).values
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            for h in (5, 10, 20):
                f[f"fwd{h}"] = (c.shift(-h) / c - 1).values
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    res = []
    for h in (5, 10, 20):
        g = df[(df["pos"] % h == 0)].dropna(subset=[f"fwd{h}"]).copy()
        drift = g.groupby("coin")[f"fwd{h}"].mean()
        g["ex"] = g[f"fwd{h}"] - g["coin"].map(drift)
        g = g[g["rc"]]
        for feat in ["slip", "rise_low", "ret5", "ret20", "volr", "clv", "wide", "vol_rel"]:
            gg = g.dropna(subset=[feat, "ex"])
            if len(gg) < 30:
                continue
            rho, p = stats.spearmanr(gg[feat], gg["ex"])
            q = pd.qcut(gg[feat].rank(method="first"), 3, labels=False)
            m = gg.groupby(q)["ex"].mean()
            lo, hi = gg[q == 0]["ex"], gg[q == 2]["ex"]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            res.append({"h": h, "feat": feat, "n": len(gg), "rho": round(rho, 3), "p": round(p, 4),
                        "ex_low3": round(m.iloc[0] * 100, 2), "ex_mid3": round(m.iloc[1] * 100, 2),
                        "ex_high3": round(m.iloc[2] * 100, 2), "t_high_minus_low": round(t, 2)})
    out["features_vs_excess_rising_calm"] = pd.DataFrame(res)
    # overall rising calm excess by horizon, and by weekday (h=5)
    s = []
    for h in (5, 10, 20):
        g = df[(df["pos"] % h == 0)].dropna(subset=[f"fwd{h}"]).copy()
        drift = g.groupby("coin")[f"fwd{h}"].mean()
        g["ex"] = g[f"fwd{h}"] - g["coin"].map(drift)
        gr = g[g["rc"]]["ex"]
        s.append({"h": h, "n": len(gr), "mean_ex%": round(gr.mean() * 100, 2),
                  "t": round(gr.mean() / (gr.std() / np.sqrt(len(gr))), 2)})
    out["rising_calm_excess_overall"] = pd.DataFrame(s)
    # 1-day forward by weekday in rising calm
    d = df.copy()
    d["fwd1"] = np.nan
    parts = []
    for (coin, w), f in df.groupby(["coin", "win"]):
        pass
    # book daily in regime
    bk = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            b = data["bars"][coin][w]
            rcv = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            dd = dd.copy().reset_index(drop=True)
            dd["rc_prev"] = pd.Series(rcv[:len(dd)]).shift(1).values if len(rcv) >= len(dd) else np.nan
            dd["coin"] = coin; dd["win"] = w
            dd["wd"] = pd.to_datetime(dd["day"]).dt.weekday
            bk.append(dd)
    bd = pd.concat(bk, ignore_index=True)
    bd = bd[bd["rc_prev"] == True]
    out["coin_return_by_weekday_rc"] = bd.groupby("wd")["coin_return"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))]).round(4)
    out["book_return_by_window_rc"] = bd.groupby("win")[["book_return", "coin_return"]].mean().round(4)
    return out

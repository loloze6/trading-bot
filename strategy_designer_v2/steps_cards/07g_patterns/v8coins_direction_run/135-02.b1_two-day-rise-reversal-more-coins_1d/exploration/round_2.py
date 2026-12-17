def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    # ---- weekday: one value per calendar day (mean across coins), by regime and by year
    dd = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            b = data["bars"][coin][w].reset_index(drop=True)
            x = d.copy().reset_index(drop=True)
            x["coin"] = coin; x["w"] = w
            x["day"] = pd.to_datetime(x["day"])
            bb = b.copy(); bb["day"] = pd.to_datetime(bb["timestamp"]).dt.normalize()
            if bb["day"].dt.tz is not None:
                bb["day"] = bb["day"].dt.tz_localize(None)
            if x["day"].dt.tz is not None:
                x["day"] = x["day"].dt.tz_localize(None)
            lastreg = bb.groupby("day").last()[["regime_trend", "regime_agitation"]]
            lastreg["reg_prev"] = (lastreg["regime_trend"].astype(str) + "_" +
                                   lastreg["regime_agitation"].astype(str)).shift(1)
            x = x.merge(lastreg[["reg_prev"]], left_on="day", right_index=True, how="left")
            # previous days' return (known at prior close)
            c = x["close"].astype(float)
            r1 = c.pct_change()
            x["sd30_prev"] = r1.rolling(30, min_periods=20).std().shift(1)
            x["z_prev"] = r1.shift(1) / x["sd30_prev"]
            x["z_ret"] = r1 / x["sd30_prev"]
            dd.append(x)
    dd = pd.concat(dd)
    dd = dd.dropna(subset=["coin_return"])
    dd["wd"] = dd["day"].dt.weekday
    dd["year"] = dd["day"].dt.year
    perday = dd.groupby(["day"]).agg(r=("coin_return", "mean"), z=("z_ret", "mean")).reset_index()
    perday["wd"] = perday["day"].dt.weekday
    perday["year"] = perday["day"].dt.year
    def tt(s):
        s = s.dropna(); n = len(s)
        return pd.Series({"n_days": n, "mean": s.mean(), "t": s.mean() / (s.std() / np.sqrt(n)) if n > 2 else np.nan})
    out["weekday, one value per day"] = perday.groupby("wd")["r"].apply(tt).unstack()
    out["weekday, scaled return per day"] = perday.groupby("wd")["z"].apply(tt).unstack()
    sat = perday[perday.wd == 5]
    out["saturday by year"] = sat.groupby("year")["r"].apply(tt).unstack()
    out["saturday minus other days Welch"] = pd.Series({
        "t": stats.ttest_ind(perday[perday.wd == 5]["r"], perday[perday.wd != 5]["r"], equal_var=False).statistic,
        "diff": perday[perday.wd == 5]["r"].mean() - perday[perday.wd != 5]["r"].mean()})
    sc = dd[dd.wd == 5]
    out["saturday by coin"] = sc.groupby("coin")["coin_return"].apply(tt).unstack()
    out["saturday by regime at prior close"] = sc.groupby("reg_prev")["coin_return"].apply(tt).unstack()
    # Saturday graded by Friday's move?
    s2 = sc.dropna(subset=["z_prev", "z_ret"])
    res = stats.linregress(s2["z_prev"], s2["z_ret"])
    out["sat scaled ret ~ fri scaled ret"] = pd.Series({"n": len(s2), "slope": res.slope, "t": res.slope / res.stderr})
    oth = dd[dd.wd != 5].dropna(subset=["z_prev", "z_ret"])
    res2 = stats.linregress(oth["z_prev"], oth["z_ret"])
    out["other days scaled ret ~ prev scaled ret"] = pd.Series({"n": len(oth), "slope": res2.slope, "t": res2.slope / res2.stderr})

    # ---- 2-day moves on grid by regime, split by window halves (w1-9, w10-18) for falling calm / rising calm
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            z2 = (c / c.shift(2) - 1) / sd30
            for h in (5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                rows.append(pd.DataFrame({
                    "coin": coin, "w": int(w[1:]), "h": h,
                    "z2": z2.iloc[idx].values, "fwd": fwd.iloc[idx].values,
                    "usd": (sd30 * np.sqrt(h)).iloc[idx].values,
                    "reg": (b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)).iloc[idx].values}))
    g = pd.concat(rows).dropna(subset=["fwd", "z2"])
    g["ex"] = g["fwd"] - g.groupby(["coin", "h"])["fwd"].transform("mean")
    g["half"] = np.where(g["w"] <= 9, "w1-9", "w10-18")
    def sl(x):
        if len(x) < 8: return pd.Series({"n": len(x), "slope": np.nan, "t": np.nan})
        r = stats.linregress(x["z2"], x["ex"])
        return pd.Series({"n": len(x), "slope": r.slope, "t": r.slope / r.stderr})
    out["h5 slope ex~z2, falling_calm by half"] = g[(g.h == 5) & (g.reg == "falling_calm")].groupby("half").apply(sl)
    out["h5 slope ex~z2, falling_calm by coin"] = g[(g.h == 5) & (g.reg == "falling_calm")].groupby("coin").apply(sl)
    out["h5 slope ex~z2, falling_calm by sign"] = g[(g.h == 5) & (g.reg == "falling_calm")].assign(
        s=lambda x: np.where(x.z2 > 0, "up", "down")).groupby("s").apply(sl)
    ca = g[(g.reg == "choppy_agitated")]
    out["choppy agitated falls only, slope ex~z2"] = ca[ca.z2 < 0].groupby("h").apply(sl)
    out["choppy agitated rises only, slope ex~z2"] = ca[ca.z2 > 0].groupby("h").apply(sl)
    out["choppy agitated falls by coin h10"] = ca[(ca.z2 < 0) & (ca.h == 10)].groupby("coin")["ex"].agg(["count", "mean"])
    return out

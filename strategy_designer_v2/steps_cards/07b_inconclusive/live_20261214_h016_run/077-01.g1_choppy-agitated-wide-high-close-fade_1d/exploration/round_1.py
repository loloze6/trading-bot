def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin drift over all windows
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].pct_change().dropna())
        drift = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            rng = (h - l)
            relr = rng / c
            wide = relr / relr.rolling(30, min_periods=10).mean()
            clv = np.where(rng > 0, 2 * (c - (h + l) / 2) / rng, 0.0)
            r = c.pct_change()
            s30 = r.rolling(30, min_periods=10).std()
            strength = 2 * (c - (h + l) / 2) / c / s30
            d = pd.DataFrame({
                "coin": coin, "win": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "wide": wide, "clv": clv, "strength": strength,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "vol": b["volume"] / b["volume"].rolling(30, min_periods=10).mean(),
                "r_prev5": c / c.shift(5) - 1,
            })
            for hh in (1, 2, 3, 5):
                d[f"f{hh}"] = c.shift(-hh) / c - 1 - drift * hh
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    reg = D[(D.trend == "choppy") & (D.agit == "agitated")].copy()
    reg["short1"] = -reg["f1"]

    def tday(x, col):
        x = x.dropna(subset=[col])
        g = x.groupby("day")[col].sum()
        n = len(x)
        if n < 3: return pd.Series({"n": n, "mean": np.nan, "t_day": np.nan})
        m = x[col].mean()
        t = g.mean() / (g.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan
        return pd.Series({"n": n, "days": len(g), "mean": m, "t_day": t})

    cases = reg[reg.fc <= -2].copy()
    out = {}
    hz = {}
    for hh in (1, 2, 3, 5):
        cases[f"s{hh}"] = -cases[f"f{hh}"]
        hz[f"h{hh}"] = tday(cases, f"s{hh}")
    out["cases_by_horizon"] = pd.DataFrame(hz).T
    out["cases_by_coin"] = cases.groupby("coin").apply(lambda x: tday(x, "s1"))
    out["cases_by_year"] = cases.groupby("year").apply(lambda x: tday(x, "s1"))
    cases["fq"] = pd.qcut(cases["fc"].rank(method="first"), 4, labels=["q1_strongest", "q2", "q3", "q4_weakest"])
    out["cases_by_forecast_quartile"] = cases.groupby("fq").apply(lambda x: tday(x, "s1"))
    cases["vq"] = pd.qcut(cases["vol"].rank(method="first"), 3, labels=["lowvol", "mid", "highvol"])
    out["cases_by_volume_tercile"] = cases.groupby("vq").apply(lambda x: tday(x, "s1"))
    cases["p5"] = np.where(cases["r_prev5"] > 0, "up5", "down5")
    out["cases_by_prior5d"] = cases.groupby("p5").apply(lambda x: tday(x, "s1"))
    # whole regime: grading by signed strength among wide days
    w = reg[reg.wide > 1].copy()
    w["sq"] = pd.qcut(w["strength"].rank(method="first"), 6, labels=False)
    out["wide_days_by_strength_sextile_short_next"] = w.groupby("sq").apply(lambda x: pd.concat([tday(x, "short1"), pd.Series({"mean_strength": x.strength.mean()})]))
    nw = reg[reg.wide <= 1].copy()
    nw["sq"] = pd.qcut(nw["strength"].rank(method="first"), 4, labels=False)
    out["narrow_days_by_strength_quartile_short_next"] = nw.groupby("sq").apply(lambda x: tday(x, "short1"))
    out["regime_rows"] = len(reg)
    out["all_regime_short_next"] = tday(reg, "short1")
    return out

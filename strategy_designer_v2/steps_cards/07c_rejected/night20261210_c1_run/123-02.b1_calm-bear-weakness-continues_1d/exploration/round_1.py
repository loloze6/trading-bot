def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r20 = c / c.shift(20) - 1
            rng = (b["high"] - b["low"]) / c
            vr = b["volume"] / b["volume"].rolling(60, min_periods=20).median()
            rr = rng / rng.rolling(60, min_periods=20).mean()
            clim = (vr * rr)
            clim_max20 = clim.rolling(20, min_periods=5).max()
            # usual 20d swing for grading
            sd20 = r20.rolling(120, min_periods=40).std()
            for h in (5, 10, 20):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "coin": coin, "w": w, "h": h,
                    "r20": r20.iloc[idx].values, "z20": (r20 / sd20).iloc[idx].values,
                    "fwd": fwd.iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values,
                    "climax": clim_max20.iloc[idx].values,
                    "year": pd.to_datetime(b["timestamp"]).dt.year.iloc[idx].values,
                    "day": pd.to_datetime(b["timestamp"]).dt.floor("D").iloc[idx].values,
                })
                rows.append(d)
    df = pd.concat(rows)
    df = df.dropna(subset=["fwd"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    df["reg"] = df["trend"].astype(str) + " " + df["agit"].astype(str)
    out = {}
    def summ(g):
        n = len(g)
        m = g["ex"].mean(); s = g["ex"].std()
        dd = g.groupby("day")["ex"].sum()
        t = m / (dd.std() * np.sqrt(len(dd)) / n) if len(dd) > 2 and dd.std() > 0 else np.nan
        return pd.Series({"n": n, "mean_ex": m, "mean_fwd": g["fwd"].mean(), "t_day": t})
    dn = df[df["r20"] < 0].copy()
    # by regime and h, weak coins only
    out["weak_by_regime_h"] = dn.groupby(["reg", "h"]).apply(summ)
    fc = dn[dn["reg"] == "falling calm"].copy()
    fc["q"] = fc.groupby("h")["r20"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    out["fallcalm_by_dropquartile_h (0=deepest)"] = fc.groupby(["h", "q"]).apply(summ)
    fa = dn[dn["reg"] == "falling agitated"].copy()
    fa["q"] = fa.groupby("h")["r20"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    out["fallagit_by_dropquartile_h"] = fa.groupby(["h", "q"]).apply(summ)
    f10 = fc[fc["h"] == 10]
    out["fallcalm_h10_by_window"] = f10.groupby("w").apply(summ)
    out["fallcalm_h10_by_coin"] = f10.groupby("coin").apply(summ)
    f10 = f10.copy()
    f10["clq"] = pd.qcut(f10["climax"], 3, labels=False, duplicates="drop")
    out["fallcalm_h10_by_climax_tercile(2=recent climax)"] = f10.groupby("clq").apply(summ)
    # all falling calm days (incl up) by r20 sign
    allfc = df[(df["reg"] == "falling calm") & (df["h"] == 10)].copy()
    allfc["q"] = pd.qcut(allfc["r20"], 5, labels=False)
    out["fallcalm_h10_all_by_r20_quintile"] = allfc.groupby("q").apply(summ)
    # slope of ex on r20 by regime, h=10, all r20
    sl = {}
    for reg, g in df[df["h"] == 10].dropna(subset=["r20"]).groupby("reg"):
        if len(g) > 30:
            r = stats.linregress(g["r20"], g["ex"])
            sl[reg] = (len(g), r.slope, r.slope / r.stderr)
    out["slope_ex_on_r20_h10_by_regime (n,slope,t)"] = pd.DataFrame(sl, index=["n", "slope", "t"]).T
    return out

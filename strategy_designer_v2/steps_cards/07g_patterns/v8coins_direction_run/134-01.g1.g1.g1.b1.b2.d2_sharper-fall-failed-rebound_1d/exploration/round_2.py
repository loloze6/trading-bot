def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        grid = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(20, min_periods=15).std()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "zfall": (r1 / vol).shift(2),
                "slide": c / c.shift(2) - 1,
                "slide_z": (c / c.shift(2) - 1) / vol.shift(2),
                "r3z": (c / c.shift(3) - 1) / (vol.shift(3) * np.sqrt(3)),
                "r20": c / c.shift(20) - 1,
                "dist_hi20": c / c.rolling(20).max() - 1,
                "fwd1": c.shift(-1) / c - 1,
                "fwd10": c.shift(-H) / c - 1,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "wd": ts.dt.weekday.values, "yr": ts.dt.year.values,
                "alloc": b["postRebalance_current_allocation"].astype(float).values,
                "day": ts.dt.floor("D").values,
            })
            df["cell"] = df["pos"] // H
            grid += list(df.loc[df["pos"] % H == 0, "fwd10"].dropna())
            rows.append(df)
        drift[coin] = np.mean(grid) if grid else np.nan
    A = pd.concat(rows, ignore_index=True)
    A["adj10"] = A["fwd10"] - A["coin"].map(drift)
    A["reg"] = A["trend"].astype(str) + " " + A["agit"].astype(str)

    def fic(mask):
        e = A[mask & A["fwd10"].notna()]
        return e.groupby(["coin", "win", "cell"]).head(1)

    def summ(x):
        x = x.dropna(); n = len(x)
        if n < 3: return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean%": 100*x.mean(), "t": x.mean()/(x.std()/np.sqrt(n))})

    def slope(e, xcol, ycol="adj10"):
        e = e[[xcol, ycol]].dropna()
        if len(e) < 8: return pd.Series({"n": len(e), "slope": np.nan, "t": np.nan, "spearman": np.nan})
        r = stats.linregress(e[xcol], e[ycol])
        return pd.Series({"n": len(e), "slope%": 100*r.slope, "t": r.slope/r.stderr,
                          "spearman": stats.spearmanr(e[xcol], e[ycol])[0]})

    out = {}
    fc = A["reg"] == "falling calm"
    cc = A["reg"] == "choppy calm"
    calm = A["agit"] == "calm"

    # 1. Falling calm: sharp fall then slide vs rebound, Welch, and per-window / per-coin sign
    s_sl = fic(fc & (A["zfall"] < -1.5) & (A["slide"] < 0))
    s_rb = fic(fc & (A["zfall"] < -1.5) & (A["slide"] >= 0))
    w = stats.ttest_ind(s_sl["adj10"], s_rb["adj10"], equal_var=False)
    out["1 FC sharp: slide minus rebound adj10"] = pd.Series({"n_slide": len(s_sl), "n_reb": len(s_rb),
        "diff%": 100*(s_sl["adj10"].mean()-s_rb["adj10"].mean()), "welch_t": w.statistic})
    out["1b FC sharp+slide by coin"] = s_sl.groupby("coin")["adj10"].apply(summ).unstack()
    out["1c FC sharp+slide by window"] = s_sl.groupby("win")["adj10"].apply(summ).unstack()

    # 2. Graded: 3-day vol-scaled return -> adj10, by regime (all grid cases)
    e = fic(A["r3z"].notna())
    out["2 slope adj10 on r3z by regime"] = e.groupby("reg").apply(lambda g: slope(g, "r3z"))
    out["2b slope adj10 on r20 by regime"] = e.groupby("reg").apply(lambda g: slope(g, "r20"))
    out["2c slope adj10 on dist_hi20 by regime"] = e.groupby("reg").apply(lambda g: slope(g, "dist_hi20"))

    # 3. Calm regimes overall: adj10 mean by regime, and choppy calm by window/coin
    out["3 adj10 by regime (all grid)"] = e.groupby("reg")["adj10"].apply(summ).unstack()
    ecc = e[e["reg"] == "choppy calm"]
    out["3b choppy calm adj10 by coin"] = ecc.groupby("coin")["adj10"].apply(summ).unstack()
    out["3c choppy calm adj10 by year"] = ecc.groupby("yr")["adj10"].apply(summ).unstack()

    # 4. In calm markets, failed rebound after any fall: graded by total 3-day drop r3z
    ef = fic(calm & (A["zfall"] < 0) & (A["slide"] < 0))
    out["4 calm failed rebound: slope on r3z by trend"] = ef.groupby("trend").apply(lambda g: slope(g, "r3z"))
    ef2 = ef[ef["trend"] == "falling"].copy()
    if len(ef2) > 30:
        ef2["q"] = pd.qcut(ef2["r3z"], 4, labels=False)
        out["4b FC failed rebound r3z quartile"] = ef2.groupby("q")["adj10"].apply(summ).unstack()

    # 5. Friday effect: by year and regime
    fr = A[A["wd"] == 4]
    out["5 Friday fwd1 by year"] = fr.groupby("yr")["fwd1"].apply(summ).unstack()
    out["5b Friday fwd1 by regime"] = fr.groupby("reg")["fwd1"].apply(summ).unstack()
    out["5c Friday minus other days Welch"] = pd.Series({"t": stats.ttest_ind(fr["fwd1"].dropna(),
        A[A["wd"] != 4]["fwd1"].dropna(), equal_var=False).statistic})
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    bars = data["bars"]
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lc = np.log(c)
            oth = [k for k in range(1, 12) if f"other_close_{k}" in df.columns]
            olr = []
            for k in oth:
                oc = pd.to_numeric(df[f"other_close_{k}"], errors="coerce")
                olr.append(np.log(oc).diff(3))
            om = pd.concat(olr, axis=1)
            mkt = om.mean(axis=1, skipna=True)
            breadth = (np.sign(om).where(om.notna())).mean(axis=1)
            own = lc.diff(3)
            ownvol = own.abs().rolling(60, min_periods=20).mean().shift(1)
            mktvol = mkt.abs().rolling(60, min_periods=20).mean().shift(1)
            fwd = c.shift(-3) / c - 1
            d1 = lc.diff(1)
            vol20 = d1.rolling(20).std()
            vol_rank = vol20.rolling(365, min_periods=120).rank(pct=True)
            ts = pd.to_datetime(df["timestamp"])
            g = pd.DataFrame({
                "coin": coin, "win": w, "day": ts.dt.floor("D"),
                "wd": ts.dt.weekday, "year": ts.dt.year,
                "own": own, "mkt": mkt, "mkts": mkt / mktvol, "owns": own / ownvol,
                "gap": (mkt - own) / ownvol, "breadth": breadth,
                "fwd": fwd, "trend": df["regime_trend"], "agit": df["regime_agitation"],
                "fc": pd.to_numeric(df["forecast"], errors="coerce"),
                "volr": vol_rank,
            })
            g = g.iloc[::3]
            rows.append(g)
    X = pd.concat(rows, ignore_index=True).dropna(subset=["fwd", "mkts", "gap"])
    drift = X.groupby("coin")["fwd"].transform("mean")
    X["ufwd"] = X["fwd"] - drift

    def clus(v, days):
        s = pd.Series(v.values, index=days.values)
        dev = s - s.mean()
        ds = dev.groupby(level=0).sum()
        G = len(ds); n = len(s)
        se = np.sqrt(G / (G - 1) * (ds ** 2).sum()) / n
        return s.mean(), s.mean() / se, n, G

    out = {}
    res = []
    for name, sub in [("all", X)] + [(t, X[X.trend == t]) for t in ["rising", "falling", "choppy"]] + \
            [(a, X[X.agit == a]) for a in ["calm", "agitated"]]:
        for sig in ["mkts", "gap", "owns", "breadth"]:
            s = sub[sig].clip(-5, 5) if sig != "breadth" else sub[sig]
            m, t, n, G = clus(s * sub["ufwd"], sub["day"])
            res.append({"set": name, "signal": sig, "mean": m, "t": t, "n": n, "days": G})
    out["signal x unusual fwd, clustered"] = pd.DataFrame(res)

    # gap quintiles conditional on broad move (|breadth| high), signed in market direction
    B = X[X.breadth.abs() >= 0.6].copy()
    B["dir"] = np.sign(B["mkt"])
    B["gap_d"] = B["gap"] * B["dir"]
    B["fwd_d"] = B["ufwd"] * B["dir"]
    B["q"] = pd.qcut(B["gap_d"], 5, labels=False, duplicates="drop")
    out["broad moves: fwd in mkt dir by gap quintile"] = B.groupby("q").agg(
        gap=("gap_d", "mean"), fwd=("fwd_d", "mean"), n=("fwd_d", "size"),
        hit=("fwd_d", lambda x: (x > 0).mean()))
    # own large moves reversal
    X["oq"] = pd.qcut(X["owns"], 5, labels=False, duplicates="drop")
    out["own scaled move quintile -> ufwd"] = X.groupby(["oq"]).agg(owns=("owns", "mean"), ufwd=("ufwd", "mean"), n=("ufwd", "size"))
    out["own quintile x trend"] = X.groupby(["trend", "oq"])["ufwd"].mean().unstack()
    X["vq"] = pd.qcut(X["volr"], 4, labels=False, duplicates="drop")
    out["vol rank quartile -> fwd"] = X.groupby("vq").agg(fwd=("fwd", "mean"), n=("fwd", "size"))
    out["weekday -> fwd"] = X.groupby("wd").agg(fwd=("fwd", "mean"), n=("fwd", "size"))
    # book by regime
    br = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            v = df["postRebalance_total_value"].astype(float)
            r = v.pct_change()
            br.append(pd.DataFrame({"r": r, "trend": df["regime_trend"].shift(1), "agit": df["regime_agitation"].shift(1),
                                    "alloc": df["postRebalance_current_allocation"].shift(1)}))
    BR = pd.concat(br).dropna(subset=["r"])
    BR = BR[BR.alloc.abs() > 0]
    out["book bar return by agitation (in pos)"] = BR.groupby("agit")["r"].agg(["mean", "std", "size"])
    out["book long vs short"] = BR.groupby(np.sign(BR.alloc))["r"].agg(["mean", "std", "size"])
    return out

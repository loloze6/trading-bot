def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            sw = r.rolling(10).std() / r.rolling(90).std() - 1
            ret10 = c / c.shift(10) - 1
            ret20 = c / c.shift(20) - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            raw = b.get("debug_info.components.swing_growth.last_history_value")
            for h in (1, 3, 5, 10, 20):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "w": w, "year": pd.to_datetime(b["timestamp"]).dt.year.values[idx],
                                  "h": h, "rc": rc.values[idx], "sw": sw.values[idx],
                                  "raw": (raw.values[idx] if raw is not None else np.nan),
                                  "fc": b["forecast"].values[idx], "ret10": ret10.values[idx],
                                  "ret20": ret20.values[idx], "fwd": fwd.values[idx]})
                rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["fwd"])
    # drift per coin per h over all bars (non-overlapping)
    drift = D.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    sd = D.groupby(["coin", "h"])["fwd"].std().rename("usual")
    D = D.join(drift, on=["coin", "h"]).join(sd, on=["coin", "h"])
    D["ex"] = D["fwd"] - D["drift"]
    R = D[D.rc & D.sw.notna()].copy()
    out = {}
    # correlation of swing growth with excess fwd, per horizon
    t = []
    for h, g in R.groupby("h"):
        rho, p = stats.spearmanr(g["sw"], g["ex"])
        sl = stats.linregress(g["sw"], g["ex"])
        t.append({"h": h, "n": len(g), "spearman": rho, "slope": sl.slope, "t_slope": sl.slope / sl.stderr,
                  "mean_ex": g.ex.mean(), "mean_fwd": g.fwd.mean()})
    out["rc: swing growth vs excess fwd by horizon"] = pd.DataFrame(t)
    # quintiles at h=5 and h=10
    for h in (5, 10, 20):
        g = R[R.h == h].copy()
        g["q"] = pd.qcut(g["sw"], 5, labels=False)
        out[f"rc h{h} by swing quintile"] = g.groupby("q").agg(n=("ex", "size"), sw=("sw", "mean"),
            ex=("ex", "mean"), t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))), up=("fwd", lambda x: (x > 0).mean()))
    # widening split by sign of 10d return, h5
    g = R[(R.h == 5)].copy()
    g["wide"] = pd.qcut(g["sw"], 2, labels=["narrow", "wide"])
    g["dir10"] = np.where(g["ret10"] > 0, "up10", "down10")
    out["rc h5 wide x 10d direction"] = g.groupby(["wide", "dir10"]).agg(n=("ex", "size"), ex=("ex", "mean"),
        t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    g = R[(R.h == 10)].copy()
    g["wide"] = pd.qcut(g["sw"], 2, labels=["narrow", "wide"])
    g["dir10"] = np.where(g["ret10"] > 0, "up10", "down10")
    out["rc h10 wide x 10d direction"] = g.groupby(["wide", "dir10"]).agg(n=("ex", "size"), ex=("ex", "mean"),
        t=("ex", lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    # by coin at h5: slope t
    t = []
    for cn, gg in R[R.h == 5].groupby("coin"):
        if len(gg) > 10:
            sl = stats.linregress(gg["sw"], gg["ex"])
            t.append({"coin": cn, "n": len(gg), "slope": sl.slope, "t": sl.slope / sl.stderr, "mean_ex": gg.ex.mean()})
    out["rc h5 slope by coin"] = pd.DataFrame(t)
    t = []
    for y, gg in R[R.h == 5].groupby("year"):
        if len(gg) > 10:
            sl = stats.linregress(gg["sw"], gg["ex"])
            t.append({"year": y, "n": len(gg), "slope": sl.slope, "t": sl.slope / sl.stderr, "mean_ex": gg.ex.mean()})
    out["rc h5 slope by year"] = pd.DataFrame(t)
    # ret10 itself as predictor in rc
    t = []
    for h, gg in R.groupby("h"):
        gg = gg.dropna(subset=["ret10", "ret20"])
        a = stats.linregress(gg["ret10"], gg["ex"]); b2 = stats.linregress(gg["ret20"], gg["ex"])
        t.append({"h": h, "t_ret10": a.slope / a.stderr, "t_ret20": b2.slope / b2.stderr, "n": len(gg)})
    out["rc: past return vs excess fwd"] = pd.DataFrame(t)
    # other regimes for comparison, h5
    A = D[D.sw.notna() & (D.h == 5)].copy()
    t = []
    for k, gg in A.groupby(A.rc):
        sl = stats.linregress(gg["sw"], gg["ex"])
        t.append({"rising_calm": k, "n": len(gg), "slope": sl.slope, "t": sl.slope / sl.stderr})
    out["h5 slope in vs out of rc"] = pd.DataFrame(t)
    return out

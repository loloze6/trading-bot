def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 7
    rows = []
    errs = 0
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            try:
                b = b.loc[:, ~b.columns.duplicated()].reset_index(drop=True)
                c = pd.Series(pd.to_numeric(b["close"], errors="coerce").to_numpy(dtype=float))
                h = pd.Series(pd.to_numeric(b["high"], errors="coerce").to_numpy(dtype=float))
                l = pd.Series(pd.to_numeric(b["low"], errors="coerce").to_numpy(dtype=float))
                n = len(c)
                ret = c.pct_change()
                f = pd.DataFrame({
                    "r1": ret.to_numpy(),
                    "r3": (c / c.shift(3) - 1).to_numpy(),
                    "r7": (c / c.shift(7) - 1).to_numpy(),
                    "r20": (c / c.shift(20) - 1).to_numpy(),
                    "vol20": ret.rolling(20).std().to_numpy(),
                    "offhigh20": (c / h.rolling(20).max() - 1).to_numpy(),
                    "offlow20": (c / l.rolling(20).min() - 1).to_numpy(),
                    "clv": ((c - l) / (h - l).replace(0, np.nan)).to_numpy(),
                    "range1": ((h - l) / c).to_numpy(),
                    "dist50": (c / c.rolling(50).mean() - 1).to_numpy(),
                    "volchg": (ret.rolling(5).std() / ret.rolling(20).std()).to_numpy(),
                    "fwd1": (c.shift(-1) / c - 1).to_numpy(),
                    "fwd3": (c.shift(-3) / c - 1).to_numpy(),
                    "fwd7": (c.shift(-7) / c - 1).to_numpy(),
                    "fwd14": (c.shift(-14) / c - 1).to_numpy(),
                })
                rt = b["regime_trend"].astype(str).to_numpy()
                ra = b["regime_agitation"].astype(str).to_numpy()
                f["reg"] = (rt == "falling") & (ra == "agitated")
                ts = pd.to_datetime(b["timestamp"].to_numpy())
                f["wd"] = np.asarray(ts.weekday)
                f["year"] = np.asarray(ts.year)
                f["coin"] = coin; f["win"] = w
                f["grid"] = (np.arange(n) % H == 0)
                rows.append(f)
            except Exception as e:
                errs += 1
    df = pd.concat(rows, ignore_index=True)
    hold = df[df["grid"]].groupby("coin")["fwd7"].mean()
    df["ex7"] = df["fwd7"] - df["coin"].map(hold)
    g = df[df["reg"] & df["grid"] & df["fwd7"].notna()].copy()
    out = {"errors": errs, "n_grid_cases_regime": len(g)}
    out["holding_7d_by_coin"] = hold
    hz = {}
    for k in ["fwd1", "fwd3", "fwd7", "fwd14"]:
        s = df[df["reg"]][k].dropna()
        hz[k] = [s.mean(), s.median(), (s > 0).mean(), len(s)]
    out["regime_horizons_overlapping"] = pd.DataFrame(hz, index=["mean", "median", "share_up", "n"]).T
    # grid-based fwd3 and fwd14 vs fwd1 in regime (brief claim)
    gg = {}
    for k, hh in [("fwd1", 1), ("fwd3", 3), ("fwd7", 7), ("fwd14", 14)]:
        s = df[df["reg"] & (df.index % 1 == 0)]
        s = s[s["grid"]][k].dropna()
        gg[k] = [s.mean(), s.mean() / s.std() * np.sqrt(len(s)), len(s)]
    out["regime_grid7_horizons_t"] = pd.DataFrame(gg, index=["mean", "t", "n"]).T
    feats = ["r1", "r3", "r7", "r20", "vol20", "offhigh20", "offlow20", "clv", "range1", "dist50", "volchg"]
    res, qtab = {}, {}
    for ft in feats:
        s = g[[ft, "ex7"]].replace([np.inf, -np.inf], np.nan).dropna()
        if len(s) < 20: continue
        sl = stats.linregress(s[ft], s["ex7"])
        res[ft] = [sl.slope, sl.slope / sl.stderr, stats.spearmanr(s[ft], s["ex7"])[0], len(s)]
        q = pd.qcut(s[ft].rank(method="first"), 5, labels=False)
        qtab[ft] = s.groupby(q)["ex7"].mean().values
    out["slope_t_ex7_on_feature"] = pd.DataFrame(res, index=["slope", "t", "spearman", "n"]).T
    out["ex7_by_quintile"] = pd.DataFrame(qtab, index=["q1", "q2", "q3", "q4", "q5"]).T
    out["ex7_by_coin"] = g.groupby("coin")["ex7"].agg(["mean", "count"])
    out["ex7_by_year"] = g.groupby("year")["ex7"].agg(["mean", "count"])
    ra_ = df[df["reg"] & df["fwd1"].notna()]
    out["fwd1_by_weekday_regime"] = ra_.groupby("wd")["fwd1"].agg(
        mean="mean", count="count", t=lambda x: x.mean() / x.std() * np.sqrt(len(x)))
    # after large moves in regime: fwd7 by r7 sign/size tercile, grid
    s = g[["r7", "fwd7", "ex7"]].dropna()
    s["r7q"] = pd.qcut(s["r7"].rank(method="first"), 3, labels=["low", "mid", "high"])
    out["fwd7_by_r7_tercile"] = s.groupby("r7q")["ex7"].agg(
        mean="mean", count="count", t=lambda x: x.mean() / x.std() * np.sqrt(len(x)))
    s = g[["dist50", "ex7"]].dropna()
    s["q"] = pd.qcut(s["dist50"].rank(method="first"), 3, labels=["low", "mid", "high"])
    out["ex7_by_dist50_tercile"] = s.groupby("q")["ex7"].agg(
        mean="mean", count="count", t=lambda x: x.mean() / x.std() * np.sqrt(len(x)))
    return out

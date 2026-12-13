def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    hold = {}
    H = 7
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            for i in range(0, n - H, H):
                allr.append(c[i + H] / c[i] - 1)
        hold[coin] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            ret = c.pct_change()
            f = pd.DataFrame({
                "r1": ret,
                "r3": c / c.shift(3) - 1,
                "r7": c / c.shift(7) - 1,
                "r20": c / c.shift(20) - 1,
                "vol20": ret.rolling(20).std(),
                "offhigh20": c / h.rolling(20).max() - 1,
                "offlow20": c / l.rolling(20).min() - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "range1": (h - l) / c,
                "dist50": c / c.rolling(50).mean() - 1,
                "volchg": ret.rolling(5).std() / ret.rolling(20).std(),
            })
            f["fwd1"] = c.shift(-1) / c - 1
            f["fwd3"] = c.shift(-3) / c - 1
            f["fwd7"] = c.shift(-7) / c - 1
            f["fwd14"] = c.shift(-14) / c - 1
            f["reg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["year"] = pd.to_datetime(b["timestamp"]).dt.year
            f["coin"] = coin; f["win"] = w
            f["grid"] = (np.arange(n) % H == 0)
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    df["hold7"] = df["coin"].map(hold)
    df["ex7"] = df["fwd7"] - df["hold7"]
    g = df[df["reg"] & df["grid"] & df["fwd7"].notna()]
    out = {}
    out["n_grid_cases_regime"] = len(g)
    # horizons in regime (overlapping, info) and grid
    hz = {}
    for k in ["fwd1", "fwd3", "fwd7", "fwd14"]:
        s = df[df["reg"]][k].dropna()
        hz[k] = [s.mean(), s.median(), (s > 0).mean(), len(s)]
    out["regime_horizons_overlapping"] = pd.DataFrame(hz, index=["mean", "median", "share_up", "n"]).T
    feats = ["r1", "r3", "r7", "r20", "vol20", "offhigh20", "offlow20", "clv", "range1", "dist50", "volchg"]
    res = {}
    qtab = {}
    for ft in feats:
        s = g[[ft, "ex7"]].dropna()
        if len(s) < 20: continue
        sl = stats.linregress(s[ft], s["ex7"])
        res[ft] = [sl.slope, sl.slope / sl.stderr, stats.spearmanr(s[ft], s["ex7"])[0], len(s)]
        q = pd.qcut(s[ft].rank(method="first"), 5, labels=False)
        qtab[ft] = s.groupby(q)["ex7"].mean().values
    out["slope_t_ex7_on_feature"] = pd.DataFrame(res, index=["slope", "t", "spearman", "n"]).T
    out["ex7_by_quintile"] = pd.DataFrame(qtab, index=["q1", "q2", "q3", "q4", "q5"]).T
    out["ex7_by_coin"] = g.groupby("coin")["ex7"].agg(["mean", "count"])
    out["ex7_by_year"] = g.groupby("year")["ex7"].agg(["mean", "count"])
    reg_all = df[df["reg"] & df["fwd1"].notna()]
    out["fwd1_by_weekday_regime"] = reg_all.groupby("wd")["fwd1"].agg(["mean", "count", lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    # book daily on regime
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin))
    D = pd.concat(dd)
    out["book_coin_ret_corr_days"] = D[["book_return", "coin_return"]].corr().iloc[0, 1]
    return out

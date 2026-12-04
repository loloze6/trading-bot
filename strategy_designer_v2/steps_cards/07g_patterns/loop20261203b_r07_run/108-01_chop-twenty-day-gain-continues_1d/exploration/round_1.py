def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float); op = b["open"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "fwd": c.shift(-H) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "ret1": r1,
                "ret5": c / c.shift(5) - 1,
                "ret20": c / c.shift(20) - 1,
                "ret60": c / c.shift(60) - 1,
                "pos30": (c - lo.rolling(30).min()) / (hi.rolling(30).max() - lo.rolling(30).min()),
                "vol20": r1.rolling(20).std(),
                "volratio": r1.rolling(10).std() / r1.rolling(60).std(),
                "rangew": (hi - lo) / c,
                "clv": (c - lo) / (hi - lo),
                "dist200": c / c.rolling(200, min_periods=120).mean() - 1,
                "vrel": b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean(),
                "inreg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "grid": (np.arange(len(b)) % H == 0),
            })
            f["rangew_rel"] = f["rangew"] / f["rangew"].rolling(20).mean()
            f["dd30"] = c / hi.rolling(30).max() - 1
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    G = A[A.grid & A.fwd.notna()]
    drift = G.groupby("coin")["fwd"].mean()
    usual = G.groupby("coin")["fwd"].std()
    A["ex"] = A["fwd"] - A["coin"].map(drift)
    S = A[A.grid & A.inreg & A.ex.notna()].copy()
    S["day"] = S.ts.dt.floor("D")
    out = {}
    out["n_cases_days_mean_ex"] = pd.Series({"cases": len(S), "days": S.day.nunique(),
        "mean_ex": S.ex.mean(), "mean_fwd": S.fwd.mean(), "drift_mean": drift.mean(), "usual_mean": usual.mean()})
    def tday(x):
        d = x.groupby("day")["ex"].sum(); n = x.groupby("day").size()
        m = x.ex.mean()
        dev = (x.ex - m).groupby(x.day).sum()
        se = np.sqrt((dev**2).sum()) / len(x)
        return m / se if se > 0 else np.nan
    feats = ["ret1","ret5","ret20","ret60","pos30","vol20","volratio","rangew_rel","clv","dist200","vrel","dd30"]
    res = []
    for ft in feats:
        x = S[[ft,"ex","day"]].dropna()
        if len(x) < 30: continue
        q = pd.qcut(x[ft].rank(method="first"), 3, labels=["lo","mid","hi"])
        row = {"feat": ft, "n": len(x), "spear": stats.spearmanr(x[ft], x.ex)[0]}
        for lab in ["lo","mid","hi"]:
            g = x[q == lab]
            row["ex_"+lab] = g.ex.mean(); row["t_"+lab] = tday(g)
        res.append(row)
    out["tercile_by_feature"] = pd.DataFrame(res).set_index("feat").round(4)
    S["wd"] = S.ts.dt.weekday
    out["by_weekday"] = S.groupby("wd")["ex"].agg(["count","mean"]).round(4)
    out["by_year"] = S.groupby(S.ts.dt.year)["ex"].agg(["count","mean"]).round(4)
    out["by_coin"] = S.groupby("coin")["ex"].agg(["count","mean"]).round(4)
    # book
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; D.append(d)
    D = pd.concat(D)
    out["book_ret_stats"] = D["book_return"].describe().round(5)
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            T.append(t)
    T = pd.concat(T) if T else pd.DataFrame()
    if len(T):
        T["dur_d"] = T["duration_minutes"] / 1440
        out["trades"] = pd.Series({"n": len(T), "mean_net": T.net_profit_loss_percent.mean(),
            "median_dur_d": T.dur_d.median(), "win_share": (T.net_profit_loss_percent > 0).mean()}).round(4)
    return out

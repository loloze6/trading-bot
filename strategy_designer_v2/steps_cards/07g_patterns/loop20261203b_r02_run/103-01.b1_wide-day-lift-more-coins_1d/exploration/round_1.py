def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; hi = b["high"]; lo = b["low"]; op = b["open"]; v = b["volume"]
            rng = (hi - lo)
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "rr": rng / rng.rolling(20, min_periods=20).mean() - 1,
                "ret1": c / c.shift(1) - 1,
                "ret5p": c / c.shift(5) - 1,
                "ret20p": c / c.shift(20) - 1,
                "clv": (c - lo) / rng.replace(0, np.nan),
                "dist20hi": c / hi.rolling(20, min_periods=20).max() - 1,
                "dist20lo": c / lo.rolling(20, min_periods=20).min() - 1,
                "volr": v / v.rolling(20, min_periods=20).mean() - 1,
                "vol20": (c / c.shift(1) - 1).rolling(20, min_periods=20).std(),
                "fwd": c.shift(-H) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "fwd10": c.shift(-10) / c - 1,
                "inreg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
                "fc": b["forecast"],
                "pos": np.arange(len(b)),
            })
            g = f[f["pos"] % H == 0]
            allr.append(g["fwd"].dropna())
            rows.append(g)
        drift[coin] = pd.concat(allr).mean()
    df = pd.concat(rows)
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    df["day"] = df["ts"].dt.floor("D")
    df["wd"] = df["ts"].dt.weekday
    r = df[df["inreg"]].dropna(subset=["ex"])
    out = {}
    out["n_inreg_grid"] = len(r)
    out["mean_ex_inreg"] = r["ex"].mean()
    def tday(s, d):
        x = pd.Series(s.values, index=d.values).groupby(level=0).sum()
        D = len(x); n = len(s)
        m = s.mean()
        dev = pd.Series((s - m).values, index=d.values).groupby(level=0).sum()
        se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
        return m / se if se > 0 else np.nan
    out["t_ex_inreg"] = tday(r["ex"], r["day"])
    feats = ["rr", "ret1", "ret5p", "ret20p", "clv", "dist20hi", "dist20lo", "volr", "vol20", "fc"]
    sp = []
    for ft in feats:
        q = r.dropna(subset=[ft])
        rho, p = stats.spearmanr(q[ft], q["ex"])
        try:
            qq = pd.qcut(q[ft].rank(method="first"), 4, labels=False)
            m = q.groupby(qq)["ex"].mean()
            tq = [tday(q.loc[qq == k, "ex"], q.loc[qq == k, "day"]) for k in range(4)]
        except Exception:
            m = pd.Series([np.nan]*4); tq = [np.nan]*4
        sp.append({"feat": ft, "n": len(q), "rho": rho, "p": p,
                   "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[3],
                   "t_q1": tq[0], "t_q4": tq[3]})
    out["features_vs_ex5"] = pd.DataFrame(sp).set_index("feat")
    # horizons for rr and dist20lo
    hz = []
    for ft in ["rr", "ret5p", "ret20p", "dist20hi", "dist20lo", "clv"]:
        for h in ["fwd1", "fwd", "fwd10"]:
            q = r.dropna(subset=[ft, h])
            rho, p = stats.spearmanr(q[ft], q[h])
            hz.append({"feat": ft, "h": h, "rho": rho, "p": p, "n": len(q)})
    out["horizons"] = pd.DataFrame(hz)
    out["by_weekday"] = r.groupby("wd")["ex"].agg(["count", "mean"])
    out["by_year"] = r.groupby(r["ts"].dt.year)["ex"].agg(["count", "mean"])
    out["by_coin"] = r.groupby("coin")["ex"].agg(["count", "mean"])
    out["by_window"] = r.groupby("win")["ex"].agg(["count", "mean"])
    # 2-way: rr x ret1 sign
    q = r.dropna(subset=["rr", "ret1"])
    q = q.assign(wide=q["rr"] > q["rr"].median(), up=q["ret1"] > 0)
    out["rr_x_daysign"] = q.groupby(["wide", "up"])["ex"].agg(["count", "mean"])
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            tr.append(t.assign(coin=coin))
    if tr:
        T = pd.concat(tr)
        out["trades"] = pd.Series({"n": len(T), "mean_net": T["net_profit_loss_percent"].mean(),
                                   "win_share": (T["net_profit_loss_percent"] > 0).mean(),
                                   "mean_days": T["duration_minutes"].mean() / 1440})
    return out

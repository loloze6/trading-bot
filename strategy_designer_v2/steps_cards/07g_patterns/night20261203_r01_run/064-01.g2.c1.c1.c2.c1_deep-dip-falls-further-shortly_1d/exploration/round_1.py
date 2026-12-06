def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].values
            r = pd.Series(c[H::H]) / pd.Series(c[:-H:H]).values - 1 if len(c) > H else pd.Series(dtype=float)
            allret.append(r)
        drift = pd.concat(allret).mean() if allret else 0
        usual = pd.concat(allret).std() if allret else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            cl = b["close"]; v = b["volume"]
            f = pd.DataFrame({"coin": coin, "win": w})
            f["ts"] = pd.to_datetime(b["timestamp"])
            f["fwd"] = cl.shift(-H) / cl - 1
            f["ex"] = (f["fwd"] - drift) / usual
            f["exraw"] = f["fwd"] - drift
            f["r1"] = cl.pct_change()
            f["r3"] = cl.pct_change(3)
            f["r10"] = cl.pct_change(10)
            f["r30"] = cl.pct_change(30)
            f["hi30"] = cl / cl.rolling(30).max() - 1
            f["lo30"] = cl / cl.rolling(30).min() - 1
            rng = (b["high"] - b["low"])
            f["clpos"] = (cl - b["low"]) / rng.replace(0, np.nan)
            f["rngrel"] = rng / cl / (rng / cl).rolling(30).mean()
            f["vol30"] = v.rolling(30).sum() / v.shift(30).rolling(30).sum()
            f["vol5"] = v.rolling(5).mean() / v.rolling(30).mean()
            lr = np.log(cl).diff()
            f["vlt"] = lr.rolling(10).std() / lr.rolling(60).std()
            f["ma50"] = cl / cl.rolling(50).mean() - 1
            f["wd"] = f["ts"].dt.weekday
            f["reg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            f = f.iloc[::H]
            rows.append(f)
    d = pd.concat(rows)
    d = d[d["reg"] & d["fwd"].notna()].copy()
    d["day"] = d["ts"].dt.floor("D")
    out = {"cases": len(d), "days": d["day"].nunique(),
           "mean_ex_raw_pct": d["exraw"].mean() * 100}
    def tday(s, days):
        g = s.groupby(days).sum()
        n = len(s); m = s.mean()
        se = np.sqrt(((s - m).groupby(days).sum() ** 2).sum()) / n
        return m / se if se > 0 else np.nan
    res = []
    for col in ["r1", "r3", "r10", "r30", "hi30", "lo30", "clpos", "rngrel", "vol30", "vol5", "vlt", "ma50"]:
        x = d[[col, "ex", "exraw", "day"]].dropna()
        rho, p = stats.spearmanr(x[col], x["ex"])
        q = pd.qcut(x[col], 5, labels=False, duplicates="drop")
        top = x[q == q.max()]; bot = x[q == 0]
        res.append({"feat": col, "n": len(x), "rho": rho, "p": p,
                    "q1_ex_pct": bot["exraw"].mean() * 100, "q1_t": tday(bot["exraw"], bot["day"]),
                    "q5_ex_pct": top["exraw"].mean() * 100, "q5_t": tday(top["exraw"], top["day"])})
    out["features"] = pd.DataFrame(res).set_index("feat").round(3)
    out["weekday"] = d.groupby("wd")["exraw"].agg(["count", "mean"]).assign(mean=lambda t: t["mean"] * 100).round(3)
    out["by_coin"] = d.groupby("coin")["exraw"].agg(["count", "mean"]).assign(mean=lambda t: t["mean"] * 100).round(3)
    out["by_year"] = d.groupby(d["ts"].dt.year)["exraw"].agg(["count", "mean"]).assign(mean=lambda t: t["mean"] * 100).round(3)
    return out

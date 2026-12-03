def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].reset_index(drop=True)
            idx = np.arange(0, len(c) - H, H)
            if len(idx):
                allret.append(pd.Series(c.values[idx + H] / c.values[idx] - 1))
        if not allret:
            continue
        ar = pd.concat(allret)
        drift = ar.mean(); usual = ar.std()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            cl = b["close"].astype(float); v = b["volume"].astype(float)
            f = pd.DataFrame(index=b.index)
            f["coin"] = coin; f["win"] = w
            f["ts"] = pd.to_datetime(b["timestamp"])
            f["fwd"] = cl.shift(-H) / cl - 1
            f["exraw"] = f["fwd"] - drift
            f["ex"] = f["exraw"] / usual
            f["r1"] = cl.pct_change()
            f["r3"] = cl.pct_change(3)
            f["r10"] = cl.pct_change(10)
            f["r30"] = cl.pct_change(30)
            f["hi30"] = cl / cl.rolling(30).max() - 1
            f["lo30"] = cl / cl.rolling(30).min() - 1
            rng = (b["high"] - b["low"]).astype(float)
            f["clpos"] = (cl - b["low"]) / rng.replace(0, np.nan)
            rr = rng / cl
            f["rngrel"] = rr / rr.rolling(30).mean()
            f["vol30"] = v.rolling(30).sum() / v.shift(30).rolling(30).sum()
            f["vol5"] = v.rolling(5).mean() / v.rolling(30).mean()
            lr = np.log(cl).diff()
            f["vlt"] = lr.rolling(10).std() / lr.rolling(60).std()
            f["ma50"] = cl / cl.rolling(50).mean() - 1
            f["wd"] = f["ts"].dt.weekday
            f["reg"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            rows.append(f.iloc[::H])
    d = pd.concat(rows, ignore_index=True)
    d = d[d["reg"] & d["fwd"].notna()].copy()
    d["day"] = d["ts"].dt.floor("D")
    def tday(s, days):
        n = len(s)
        if n < 3: return np.nan
        m = s.mean()
        se = np.sqrt(((s - m).groupby(days).sum() ** 2).sum()) / n
        return m / se if se > 0 else np.nan
    out = {"cases": len(d), "days": d["day"].nunique(),
           "mean_ex_pct": round(d["exraw"].mean() * 100, 3),
           "t_all": round(tday(d["exraw"], d["day"]), 2)}
    res = []
    for col in ["r1", "r3", "r10", "r30", "hi30", "lo30", "clpos", "rngrel", "vol30", "vol5", "vlt", "ma50"]:
        x = d[[col, "ex", "exraw", "day"]].dropna()
        if len(x) < 50: continue
        rho, p = stats.spearmanr(x[col], x["ex"])
        q = pd.qcut(x[col].rank(method="first"), 5, labels=False)
        r = {"feat": col, "n": len(x), "rho": rho, "p": p}
        for k in range(5):
            g = x[q == k]
            r[f"q{k+1}"] = g["exraw"].mean() * 100
        r["q1_t"] = tday(x[q == 0]["exraw"], x[q == 0]["day"])
        r["q5_t"] = tday(x[q == 4]["exraw"], x[q == 4]["day"])
        res.append(r)
    out["features"] = pd.DataFrame(res).set_index("feat").round(3)
    def grp(key):
        g = d.groupby(key)
        return pd.DataFrame({"n": g["exraw"].count(), "mean_pct": g["exraw"].mean() * 100,
                             "t": g.apply(lambda s: tday(s["exraw"], s["day"]))}).round(3)
    out["weekday"] = grp("wd")
    out["by_coin"] = grp("coin")
    d["year"] = d["ts"].dt.year
    out["by_year"] = grp("year")
    # within-coin features by coin: vol30 and r30 rho per coin
    pc = []
    for coin, g in d.groupby("coin"):
        r = {"coin": coin, "n": len(g)}
        for col in ["vol30", "r30", "hi30", "r10"]:
            x = g[[col, "ex"]].dropna()
            r[col] = stats.spearmanr(x[col], x["ex"])[0] if len(x) > 20 else np.nan
        pc.append(r)
    out["rho_by_coin"] = pd.DataFrame(pc).set_index("coin").round(3)
    return out

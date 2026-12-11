def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    allgrid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(20, min_periods=10).std()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "fwd": c.shift(-H) / c - 1,
                "z3": (c / c.shift(3) - 1) / (vol * np.sqrt(3)),
                "z1": r1 / vol,
                "z10": (c / c.shift(10) - 1) / (vol * np.sqrt(10)),
                "dd60": c / c.rolling(60, min_periods=20).max() - 1,
                "age": c.rolling(60, min_periods=20).apply(lambda x: len(x) - 1 - np.argmax(x), raw=True),
                "clv": (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "volr": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
                "volr_lvl": vol / vol.rolling(60, min_periods=20).median(),
                "fc": b["forecast"].astype(float),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
            })
            g = f.iloc[::H].copy()
            allgrid.append(g)
    G = pd.concat(allgrid)
    drift = G.dropna(subset=["fwd"]).groupby("coin")["fwd"].mean()
    sd = G.dropna(subset=["fwd"]).groupby("coin")["fwd"].std()
    G["ex"] = G["fwd"] - G["coin"].map(drift)
    G["day"] = G["ts"].dt.floor("D")
    F = G[G["fa"]].dropna(subset=["ex"]).copy()
    out = {"n_fa_grid": len(F), "n_days": F["day"].nunique(),
           "fa_mean_ex": F["ex"].mean(), "fa_mean_fwd": F["fwd"].mean()}

    def ct(s, d):
        x = s.groupby(d).sum()
        n = len(s)
        if n < 3: return np.nan
        return s.mean() / (x.std(ddof=1) * np.sqrt(len(x)) / n) if x.std() > 0 else np.nan

    res = []
    for feat in ["z1", "z3", "z10", "dd60", "age", "clv", "volr", "volr_lvl", "fc"]:
        d = F.dropna(subset=[feat])
        try:
            q = pd.qcut(d[feat].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        except Exception:
            continue
        for lab in ["lo", "mid", "hi"]:
            s = d[q == lab]
            res.append({"feat": feat, "grp": lab, "n": len(s), "days": s["day"].nunique(),
                        "fmin": s[feat].min(), "fmax": s[feat].max(),
                        "mean_ex": s["ex"].mean(), "t": ct(s["ex"], s["day"])})
    out["terciles"] = pd.DataFrame(res)
    F["wd"] = F["ts"].dt.dayofweek
    out["weekday"] = F.groupby("wd")["ex"].agg(["count", "mean"])
    F["yr"] = F["ts"].dt.year
    out["year"] = F.groupby("yr")["ex"].agg(["count", "mean"])
    out["coin"] = F.groupby("coin")["ex"].agg(["count", "mean"])
    # interaction z3 x clv
    d = F.dropna(subset=["z3", "clv"])
    d["z3q"] = pd.qcut(d["z3"].rank(method="first"), 3, labels=["z3lo", "z3mid", "z3hi"])
    d["clvq"] = pd.qcut(d["clv"].rank(method="first"), 2, labels=["clvlo", "clvhi"])
    out["z3_x_clv"] = d.groupby(["z3q", "clvq"])["ex"].agg(["count", "mean"])
    d["ageq"] = pd.qcut(d["age"].rank(method="first"), 2, labels=["young", "old"])
    out["z3_x_age"] = d.groupby(["z3q", "ageq"])["ex"].agg(["count", "mean"])
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; t["win"] = w; dd.append(t)
    D = pd.concat(dd)
    D["day"] = pd.to_datetime(D["day"])
    bk = D.groupby("day")[["book_return", "coin_return"]].mean().dropna()
    out["book_all_days"] = pd.Series({"n": len(bk), "book_mean": bk["book_return"].mean(),
                                       "coin_mean": bk["coin_return"].mean()})
    return out

def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float)
            allr.append(c.pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            d = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"])})
            d["r"] = r
            d["fwd"] = c.shift(-1) / c - 1
            d["ex"] = d["fwd"] - mu
            s20 = r.rolling(20, min_periods=10).std()
            d["z"] = r / s20
            d["r5"] = c / c.shift(5) - 1
            d["z5"] = d["r5"] / (s20 * np.sqrt(5))
            rng = (b["high"] - b["low"]).astype(float)
            d["clv"] = ((c - b["low"]) / rng).where(rng > 0)
            d["wide"] = (rng / c) / (rng / c).rolling(20, min_periods=10).mean()
            ac = r.rolling(30, min_periods=20).apply(lambda x: pd.Series(x).autocorr(1), raw=True)
            d["acsig"] = ac * np.sign(r)
            d["trend"] = b["regime_trend"].values
            d["agit"] = b["regime_agitation"].values
            d["pos"] = b["postRebalance_current_allocation"].astype(float)
            d["dow"] = d["ts"].dt.dayofweek
            rows.append(d)
    D = pd.concat(rows).dropna(subset=["ex"])
    D["day"] = D["ts"].dt.floor("D")

    def stat(g):
        dm = g.groupby("day")["ex"].mean()
        n = len(dm)
        t = dm.mean() / (dm.std() / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"mean_ex_%": 100 * g["ex"].mean(), "t_day": t, "n": len(g), "days": n})

    out = {}
    out["by_regime"] = D.groupby(["trend", "agit"]).apply(stat)
    Dz = D.dropna(subset=["z"]).copy()
    Dz["zq"] = pd.cut(Dz["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])
    out["choppy_by_z"] = Dz[Dz.trend == "choppy"].groupby("zq").apply(stat)
    out["choppy_agit_by_z"] = Dz[Dz.trend == "choppy"].groupby(["agit", "zq"]).apply(stat)
    out["all_by_trend_z"] = Dz.groupby(["trend", "zq"]).apply(stat)
    D5 = D.dropna(subset=["z5"]).copy()
    D5["z5q"] = pd.cut(D5["z5"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
    out["by_trend_z5"] = D5.groupby(["trend", "z5q"]).apply(stat)
    Dc = D.dropna(subset=["clv"]).copy()
    Dc["clvq"] = pd.cut(Dc["clv"], [0, 0.2, 0.4, 0.6, 0.8, 1.0001], include_lowest=True)
    out["by_trend_clv"] = Dc.groupby(["trend", "clvq"]).apply(stat)
    Da = D.dropna(subset=["acsig"]).copy()
    Da["acq"] = pd.qcut(Da["acsig"], 5)
    out["by_ac_signed"] = Da.groupby("acq").apply(stat)
    out["by_trend_dow"] = D.groupby(["trend", "dow"]).apply(stat)
    # book days
    bd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; t["win"] = w
            bd.append(t)
    B = pd.concat(bd)
    out["book_by_window"] = B.groupby("win")[["book_return", "coin_return"]].mean() * 100
    return out

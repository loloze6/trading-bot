def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd
            nr = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "wn": int(w[1:]), "pos": np.arange(len(b)),
                               "day": ts.dt.floor("D"), "r": r, "z": z, "nr": nr,
                               "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                               "alloc": b["postRebalance_current_allocation"].astype(float),
                               "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["nr"].mean()
    d["ex"] = d["nr"] - d["coin"].map(drift)
    d = d.dropna(subset=["z", "ex"])

    def ct(sub, col="ex"):
        s = sub.dropna(subset=[col])
        if len(s) < 10:
            return pd.Series({"n": len(s), "days": np.nan, "mean_bp": np.nan, "t": np.nan})
        m = s[col].mean()
        g = (s[col] - m).groupby(s["day"]).sum()
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / max(D - 1, 1)) / len(s)
        return pd.Series({"n": len(s), "days": D, "mean_bp": m * 1e4, "t": m / se if se > 0 else np.nan})

    def slope(s, xcol, ycol="ex"):
        s = s.dropna(subset=[xcol, ycol])
        if len(s) < 20:
            return pd.Series({"n": len(s), "slope_bp": np.nan, "t_day": np.nan})
        x = s[xcol] - s[xcol].mean()
        y = s[ycol]
        bta = (x * y).sum() / (x ** 2).sum()
        res = y - y.mean() - bta * x
        g = (x * res).groupby(s["day"]).sum()
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / max(D - 1, 1)) / (x ** 2).sum()
        return pd.Series({"n": len(s), "days": D, "slope_bp": bta * 1e4, "t_day": bta / se})

    out = {}
    d["az"] = d["z"].abs()
    d["dn"] = (-d["z"]).clip(lower=0)
    d["up"] = d["z"].clip(lower=0)
    # graded slopes
    sl = {}
    sl["all |z| (two-sided)"] = slope(d, "az")
    sl["all down depth, z<0"] = slope(d[d.z < 0], "dn")
    sl["all up size, z>0"] = slope(d[d.z > 0], "up")
    for tr in ["choppy", "rising", "falling"]:
        sl[tr + " down depth"] = slope(d[(d.z < 0) & (d.trend == tr)], "dn")
        sl[tr + " up size"] = slope(d[(d.z > 0) & (d.trend == tr)], "up")
    sl["down depth x low close (clv<0.33)"] = slope(d[(d.z < 0) & (d.clv < 0.33)], "dn")
    sl["down depth x clv>=0.33"] = slope(d[(d.z < 0) & (d.clv >= 0.33)], "dn")
    out["graded slopes (bp per unit z)"] = pd.DataFrame(sl).T
    # robustness: choppy bigdown and rising bigup by window halves and by coin
    d["half"] = np.where(d.wn <= 9, "w1-w9", "w10-w18")
    cb = d[(d.trend == "choppy") & (d.z <= -1.5)]
    rb = d[(d.trend == "rising") & (d.z >= 1.5)]
    out["choppy bigdown by half"] = cb.groupby("half").apply(ct)
    out["rising bigup by half"] = rb.groupby("half").apply(ct)
    out["choppy bigdown by coin"] = cb.groupby("coin").apply(ct)
    out["rising bigup by coin"] = rb.groupby("coin").apply(ct)
    out["choppy down slope by half"] = d[(d.z < 0) & (d.trend == "choppy")].groupby("half").apply(lambda s: slope(s, "dn"))
    out["rising up slope by half"] = d[(d.z > 0) & (d.trend == "rising")].groupby("half").apply(lambda s: slope(s, "up"))
    # book's largest days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, win=w))
    dd = pd.concat(dd)
    br = dd.groupby(["win", "day"])["book_return"].mean().dropna()
    q = br.quantile([0.02, 0.98])
    out["book: share of total from top/bottom 2% days"] = pd.Series({
        "total_bp": br.sum() * 1e4,
        "top2pct_bp": br[br >= q.iloc[1]].sum() * 1e4,
        "bottom2pct_bp": br[br <= q.iloc[0]].sum() * 1e4,
        "rest_bp": br[(br > q.iloc[0]) & (br < q.iloc[1])].sum() * 1e4})
    return out

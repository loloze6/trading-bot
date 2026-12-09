def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c / c.shift(1) - 1
            nxt = c.shift(-1) / c - 1
            sd20 = r.rolling(20, min_periods=20).std()
            v = b["volume"].astype(float)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": ts, "r": r, "nxt": nxt, "z": r / sd20.shift(1),
                "sd20": sd20, "vol": v,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
            })
            # 5-day return and 20-day return
            df["r5"] = c / c.shift(5) - 1
            df["r5z"] = df["r5"] / (sd20 * np.sqrt(5))
            # vol relative to its own 120-day median
            df["volrel"] = np.log(v / v.rolling(60, min_periods=30).median().shift(1))
            df["sdrel"] = sd20 / sd20.rolling(120, min_periods=60).median()
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["nxt"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(drift)
    d["rex"] = d["r"] - d["coin"].map(d.groupby("coin")["r"].mean())
    d["reg"] = d["trend"].astype(str) + " " + d["agit"].astype(str)
    d["day"] = d["ts"].dt.floor("D")
    d["dom"] = d["ts"].dt.day
    d["dim"] = d["ts"].dt.days_in_month
    d["wd"] = d["ts"].dt.weekday

    def ct(sub, col="ex"):
        s = sub.dropna(subset=[col])
        if len(s) < 5:
            return pd.Series({"n": len(s), "mean%": np.nan, "t": np.nan, "days": 0})
        dev = s[col]
        g = dev.groupby(s["day"]).sum()
        K = len(g); N = len(s)
        se = np.sqrt((g - dev.mean() * s.groupby("day").size()).pow(2).sum() * K / max(K - 1, 1)) / N
        return pd.Series({"n": N, "mean%": dev.mean() * 100, "t": dev.mean() / se if se > 0 else np.nan, "days": K})

    out = {}
    out["by regime next-day excess"] = d.groupby("reg").apply(ct)
    d["zbin"] = pd.cut(d["z"], [-np.inf, -2, -1, -0.5, 0, 0.5, 1, 2, np.inf])
    out["z bins all regimes"] = d.groupby("zbin", observed=True).apply(ct)
    ra = d[d["reg"] == "rising agitated"]
    out["z bins rising agitated"] = ra.groupby("zbin", observed=True).apply(ct)
    for rg in ["falling calm", "rising calm", "choppy agitated", "falling agitated"]:
        out["z bins " + rg] = d[d["reg"] == rg].groupby("zbin", observed=True).apply(ct)
    # turn of month: return on the day itself
    def tom(x):
        if x["dom"] == x["dim"]: return "last"
        if x["dom"] <= 3: return "first1-3"
        if x["dom"] >= x["dim"] - 2: return "last2-3"
        return "other"
    d["tom"] = np.where(d["dom"] == d["dim"], "last", np.where(d["dom"] <= 3, "first1-3",
               np.where(d["dom"] >= d["dim"] - 3, "last2-4", "other")))
    out["turn of month same-day excess"] = d.groupby("tom").apply(lambda s: ct(s, "rex"))
    out["turn of month volrel"] = d.groupby("tom")["volrel"].agg(["mean", "count"])
    out["weekday same-day excess"] = d.groupby("wd").apply(lambda s: ct(s, "rex"))
    d["r5bin"] = pd.cut(d["r5z"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
    out["5d scaled move next-day"] = d.groupby("r5bin", observed=True).apply(ct)
    d["sdbin"] = pd.qcut(d["sdrel"], 4)
    out["vol level next-day"] = d.groupby("sdbin", observed=True).apply(ct)
    d["vbin"] = pd.qcut(d["volrel"], 5)
    out["volume surprise next-day"] = d.groupby("vbin", observed=True).apply(ct)
    # up/down day x volume surprise
    d["updn"] = np.where(d["r"] > 0, "up", "down")
    out["updn x volume quintile"] = d.groupby(["updn", "vbin"], observed=True).apply(ct)
    out["coins x windows"] = d.groupby("coin")["win"].nunique()
    return out

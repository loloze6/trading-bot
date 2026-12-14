def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"]; allr.append((c.shift(-1)/c-1).dropna())
        drift = pd.concat(allr).mean() if allr else 0.0
        for w, b in wins.items():
            b = b.copy()
            c, h, l, o = b["close"], b["high"], b["low"], b["open"]
            r1 = c.pct_change()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "nxt": c.shift(-1)/c-1,
                "nxt3": c.shift(-3)/c-1,
                "ret1": r1,
                "ret5": c/c.shift(5)-1,
                "ret20": c/c.shift(20)-1,
                "rr": (h-l)/c,
                "s30": r1.rolling(30).std(),
                "clv": (2*c-h-l)/(h-l).replace(0, np.nan),
                "body": (c-o)/(h-l).replace(0, np.nan),
                "vol": b["volume"],
                "pos": b["postRebalance_current_allocation"],
                "tr": b["regime_trend"], "ag": b["regime_agitation"]})
            df["wid"] = df["rr"]/df["rr"].rolling(30).mean()
            df["volr"] = df["vol"]/df["vol"].rolling(30).mean()
            df["r1s"] = df["ret1"]/df["s30"]
            df["r5s"] = df["ret5"]/(df["s30"]*np.sqrt(5))
            df["r20s"] = df["ret20"]/(df["s30"]*np.sqrt(20))
            df["sg"] = -(df["nxt"]-drift)
            df["gain"] = df["pos"]*df["nxt"]
            rows.append(df)
    d = pd.concat(rows)
    ca = d[(d.tr=="choppy")&(d.ag=="agitated")].dropna(subset=["nxt"])
    out = {}
    out["n coin-days choppy agitated"] = len(ca)
    def tday(x):
        g = x.groupby("day")["sg"].sum()
        n = len(x); m = x["sg"].mean()
        t = g.mean()/(g.std(ddof=1)/np.sqrt(len(g))) if len(g) > 2 else np.nan
        return pd.Series({"n": n, "mean_short_gain": m, "t_day": t})
    for f in ["r1s", "r5s", "r20s", "wid", "clv", "body", "volr", "s30"]:
        x = ca.dropna(subset=[f]).copy()
        x["q"] = pd.qcut(x[f], 5, labels=False, duplicates="drop")
        out["by quintile " + f] = x.groupby("q").apply(tday)
    out["by weekday"] = ca.groupby("wd").apply(tday)
    x = ca.dropna(subset=["wid", "clv"]).copy()
    x["wide"] = x.wid > 1
    x["cq"] = pd.cut(x.clv, [-1.01, -0.5, 0, 0.5, 1.01])
    out["wide x clv"] = x.groupby(["wide", "cq"]).apply(tday)
    out["by year"] = ca.assign(y=ca.day.dt.year).groupby("y").apply(tday)
    out["all choppy agitated"] = tday(ca)
    out["by coin"] = ca.groupby("coin").apply(tday)
    return out

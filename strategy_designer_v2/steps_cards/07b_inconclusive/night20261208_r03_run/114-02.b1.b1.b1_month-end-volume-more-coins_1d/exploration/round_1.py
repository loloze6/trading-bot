def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    sd4 = {}
    for coin, wins in data["bars"].items():
        g4 = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].values
            r4 = c[4::4] / c[:-4:4] - 1 if len(c) > 4 else []
            g4.extend(list(r4[:len(c[4::4])]))
        drift[coin] = np.mean(g4); sd4[coin] = np.std(g4, ddof=1)
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"])
            c = b["close"]; v = b["volume"]
            wd = ts.dt.weekday
            # same weekday 12-week mean (prior)
            vr = pd.Series(np.nan, index=b.index)
            for k in range(7):
                m = wd == k
                s = v[m]
                vr[m] = s / s.shift(1).rolling(12, min_periods=8).mean()
            is_me = (ts + pd.Timedelta(days=1)).dt.day == 1
            dom = ts.dt.day
            for h in [1, 2, 4, 6]:
                b[f"f{h}"] = c.shift(-h) / c - 1
            r1 = c.pct_change()
            df = pd.DataFrame({"coin": coin, "win": w, "year": ts.dt.year, "me": is_me, "dom": dom,
                               "eom_dist": (ts + pd.offsets.MonthEnd(0) - ts).dt.days,
                               "vr": vr, "fc": b["forecast"], "f1": b["f1"], "f2": b["f2"], "f4": b["f4"], "f6": b["f6"],
                               "r1": r1, "trend": b["regime_trend"], "agit": b["regime_agitation"], "date": ts.dt.normalize()})
            rows.append(df)
    d = pd.concat(rows)
    d["x4"] = d["f4"] - d["coin"].map(drift)
    out = {}
    # daily return by position relative to month turn
    d["pos"] = np.where(d["eom_dist"] <= 2, -d["eom_dist"], np.where(d["dom"] <= 5, d["dom"], 99))
    g = d.groupby("pos")["r1"].agg(["mean", "count", "std"])
    g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
    out["daily ret by pos (0=last day,1..5=first days of month, r1 = ret into that day)"] = g
    me = d[d["me"]].dropna(subset=["f4", "vr"])
    out["n month-end cases"] = len(me)
    def tt(s):
        s = s.dropna(); return pd.Series({"mean": s.mean(), "n": len(s), "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    out["month-end excess fwd by horizon"] = pd.DataFrame({f"f{h}": tt(me[f"f{h}"] - 0) for h in [1, 2, 4, 6]}).T
    out["month-end x4 by year"] = me.groupby("year")["x4"].apply(tt).unstack()
    out["month-end x4 by coin"] = me.groupby("coin")["x4"].apply(tt).unstack()
    me["vq"] = pd.qcut(me["vr"], 4, labels=False)
    out["month-end by vol-ratio quartile"] = me.groupby("vq").agg(vr=("vr", "mean"), x4=("x4", "mean"), f1=("f1", "mean"), n=("x4", "count"))
    out["month-end x4 by trend"] = me.groupby("trend")["x4"].apply(tt).unstack()
    out["month-end x4 by agit"] = me.groupby("agit")["x4"].apply(tt).unstack()
    # slope of x4 on vr by trend
    res = {}
    for k, gg in me.groupby("trend"):
        if len(gg) > 20:
            sl = stats.linregress(gg["vr"].clip(upper=4), gg["x4"])
            res[k] = (sl.slope, sl.slope / sl.stderr, len(gg))
    sl = stats.linregress(me["vr"].clip(upper=4), me["x4"])
    res["all"] = (sl.slope, sl.slope / sl.stderr, len(me))
    out["slope x4 on vr by trend (slope,t,n)"] = pd.DataFrame(res, index=["slope", "t", "n"]).T
    # volume at month turn vs usual
    out["vol ratio by pos"] = d.groupby("pos")["vr"].agg(["mean", "median", "count"])
    out["month-end vr vs today's return sign: corr vr, r1"] = float(me[["vr", "r1"]].corr().iloc[0, 1])
    return out

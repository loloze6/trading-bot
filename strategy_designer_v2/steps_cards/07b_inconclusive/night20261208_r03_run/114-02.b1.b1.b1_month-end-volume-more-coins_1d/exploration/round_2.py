def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"])
            c = b["close"]; v = b["volume"]
            wd = ts.dt.weekday
            vr = pd.Series(np.nan, index=b.index)
            for k in range(7):
                m = wd == k
                s = v[m]
                vr[m] = s / s.shift(1).rolling(12, min_periods=8).mean()
            r_next = c.shift(-1) / c - 1   # return from this close to next close
            f4 = c.shift(-4) / c - 1
            r5p = c / c.shift(5) - 1
            eom = (ts + pd.offsets.MonthEnd(0) - ts).dt.days
            dom = ts.dt.day
            pos = np.where(eom == 0, 0, np.where(dom <= 4, dom, np.where(eom <= 2, -eom, 99)))
            df = pd.DataFrame({"coin": coin, "win": w, "year": ts.dt.year, "date": ts.dt.normalize(),
                               "pos": pos, "rn": r_next, "f4": f4, "vr": vr, "r5p": r5p,
                               "r1": c.pct_change(), "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "idx": np.arange(len(b))})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # coin mean daily return over all windows
    mu = d.groupby("coin")["rn"].mean()
    d["xn"] = d["rn"] - d["coin"].map(mu)
    out = {}
    # position held from close of day at pos p to next close; date-clustered
    def clus(df, col):
        dd = df.dropna(subset=[col]).groupby("date")[col].mean()
        n = len(dd)
        return pd.Series({"mean": dd.mean(), "days": n, "t": dd.mean() / (dd.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan})
    out["excess next-day ret from close at pos (0=last day close), date-clustered"] = d.groupby("pos").apply(lambda g: clus(g, "xn"))
    # window turn = from close of pos -1 ... Hold from last close (pos 0) through day 4 = 4 days
    me = d[d["pos"] == 0].copy()
    # drift 4-day: non-overlapping grid
    g4 = d[d["idx"] % 4 == 0].dropna(subset=["f4"])
    dr4 = g4.groupby("coin")["f4"].mean()
    me["x4"] = me["f4"] - me["coin"].map(dr4)
    out["month-end x4 date-clustered, all"] = clus(me, "x4")
    out["month-end x4 by year, date-clustered"] = me.groupby("year").apply(lambda g: clus(g, "x4"))
    out["month-end x4 by trend"] = me.groupby("trend").apply(lambda g: clus(g, "x4"))
    # grade by prior 5-day return
    m2 = me.dropna(subset=["r5p", "x4"])
    sl = stats.linregress(m2["r5p"].clip(-0.5, 0.5), m2["x4"])
    out["month-end x4 on prior 5d return: slope, t, n"] = pd.Series({"slope": sl.slope, "t": sl.slope / sl.stderr, "n": len(m2)})
    m2["q"] = pd.qcut(m2["r5p"], 4, labels=False)
    out["month-end x4 by prior-5d quartile"] = m2.groupby("q").agg(r5p=("r5p", "mean"), x4=("x4", "mean"), n=("x4", "count"))
    # vr grade with sign of month-end day return
    m3 = me.dropna(subset=["vr", "x4", "r1"])
    m3["vq"] = pd.qcut(m3["vr"], 3, labels=False)
    out["month-end x4 by vr tercile and sign of last-day return"] = m3.groupby(["vq", m3["r1"] > 0])["x4"].agg(["mean", "count"])
    # non-turn grid 4-day excess for comparison: grid cases not near turn
    g4["x4"] = g4["f4"] - g4["coin"].map(dr4)
    out["grid 4d excess: pos 99 vs turn(pos in -2..4)"] = g4.groupby(g4["pos"] == 99).apply(lambda g: clus(g, "x4"))
    # volume ratio turn vs other, date-clustered medians of log vr
    d["lvr"] = np.log(d["vr"].clip(lower=1e-6))
    out["log vol ratio by pos, date-clustered"] = d.groupby("pos").apply(lambda g: clus(g, "lvr"))
    return out

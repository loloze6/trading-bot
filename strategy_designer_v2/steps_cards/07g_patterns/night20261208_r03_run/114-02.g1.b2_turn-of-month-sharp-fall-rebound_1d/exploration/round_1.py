def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float)
            r = c / c.shift(1) - 1
            nxt = c.shift(-1) / c - 1
            sd = r.rolling(20, min_periods=15).std().shift(1)
            v = b["volume"].astype(float)
            wd = ts.dt.weekday
            # volume vs same weekday mean over prior 8 weeks
            vr = pd.Series(np.nan, index=b.index)
            for d in range(7):
                m = wd == d
                vv = v[m]
                base = vv.shift(1).rolling(8, min_periods=4).mean()
                vr[m] = np.log(vv / base)
            dom = ts.dt.day
            last = (ts + pd.Timedelta(days=1)).dt.day == 1
            pos = np.where(last, "L", np.where(dom <= 3, "D" + dom.astype(str), np.where(dom <= 5, "D4-5", "other")))
            df = pd.DataFrame({"coin": coin, "w": w, "r": r, "nxt": nxt, "z": r / sd, "vr": vr,
                               "wd": wd, "pos": pos, "tom": (last | (dom <= 3)),
                               "reg": b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str),
                               "trend": b["regime_trend"].astype(str), "year": ts.dt.year})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    cm = d.groupby("coin")["r"].mean()
    d["ex"] = d["r"] - d["coin"].map(cm)
    d["nex"] = d["nxt"] - d["coin"].map(cm)
    out = {}
    def grp(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out["same-day excess by month position"] = d.groupby("pos").apply(lambda g: grp(g, "ex")).round(3)
    out["log volume vs same weekday by month position"] = d.groupby("pos").apply(lambda g: grp(g, "vr")).round(3)
    t = d.dropna(subset=["ex"])
    out["tom minus other same-day, by regime"] = t.groupby("reg").apply(lambda g: pd.Series({
        "n_tom": g.tom.sum(), "tom%": 100 * g[g.tom].ex.mean(), "oth%": 100 * g[~g.tom].ex.mean(),
        "welch_t": stats.ttest_ind(g[g.tom].ex, g[~g.tom].ex, equal_var=False).statistic})).round(3)
    out["tom minus other same-day, by year"] = t.groupby("year").apply(lambda g: pd.Series({
        "n_tom": g.tom.sum(), "diff%": 100 * (g[g.tom].ex.mean() - g[~g.tom].ex.mean()),
        "welch_t": stats.ttest_ind(g[g.tom].ex, g[~g.tom].ex, equal_var=False).statistic})).round(3)
    q = d.dropna(subset=["z", "nex"]).copy()
    q["zb"] = pd.cut(q.z, [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    out["next-day excess by scaled move bucket"] = q.groupby("zb").apply(lambda g: grp(g, "nex")).round(3)
    out["next-day excess after |z|>2 by regime and sign"] = q[q.z.abs() > 2].assign(s=np.sign(q.z)).groupby(["reg", "s"]).apply(lambda g: grp(g, "nex")).round(3)
    out["same-day excess by weekday"] = d.groupby("wd").apply(lambda g: grp(g, "ex")).round(3)
    out["next-day excess by regime"] = d.groupby("reg").apply(lambda g: grp(g, "nex")).round(3)
    v = d.dropna(subset=["vr", "nex"]).copy()
    v["vb"] = pd.qcut(v.vr, 5, labels=False)
    out["next-day excess by volume quintile (vs weekday)"] = v.groupby("vb").apply(lambda g: grp(g, "nex")).round(3)
    return out

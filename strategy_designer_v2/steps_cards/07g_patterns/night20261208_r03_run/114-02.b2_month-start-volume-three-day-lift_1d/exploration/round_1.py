def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            df = pd.DataFrame({"coin": coin, "win": w})
            df["dom"] = ts.dt.day.values
            df["dim"] = ts.dt.days_in_month.values
            df["wd"] = ts.dt.weekday.values
            df["year"] = ts.dt.year.values
            df["r0"] = (c / c.shift(1) - 1).values
            df["f1"] = (c.shift(-1) / c - 1).values
            df["f3"] = (c.shift(-3) / c - 1).values
            # same-weekday vol ratio over prior 12 weeks
            mv = sum(v.shift(7 * k) for k in range(1, 13)) / 12
            df["vr"] = (v / mv).values
            df["vr_log"] = np.log(df["vr"])
            df["r5"] = (c / c.shift(5) - 1).values
            df["vol20"] = df["r0"].rolling(20).std().values
            df["trend"] = b["regime_trend"].values
            df["agit"] = b["regime_agitation"].values
            df["pos"] = np.arange(len(b))
            df["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # mean coin drift per coin for demeaning
    d["ex1"] = d["f1"] - d.groupby("coin")["f1"].transform("mean")
    # day of month relative to turn
    d["rel"] = np.where(d["dom"] >= d["dim"] - 2, d["dom"] - d["dim"] - 1, d["dom"])
    d["relb"] = d["rel"].clip(-3, 8)
    g = d.dropna(subset=["ex1"]).groupby("relb")["ex1"]
    out["next-day excess return by day of month (rel to turn; -1 = last day)"] = pd.DataFrame(
        {"mean_bps": g.mean() * 1e4, "n": g.size(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(2)
    g = d.dropna(subset=["ex1"]).groupby("wd")["ex1"]
    out["next-day excess by weekday of bar"] = pd.DataFrame(
        {"mean_bps": g.mean() * 1e4, "n": g.size(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(2)
    # volume ratio quintile on any day vs next day excess
    dd = d.dropna(subset=["ex1", "vr_log", "r0"]).copy()
    dd["vrq"] = pd.qcut(dd["vr_log"], 5, labels=False)
    dd["rq"] = pd.qcut(dd["r0"], 5, labels=False)
    g = dd.groupby("vrq")["ex1"]
    out["next-day excess by same-weekday volume ratio quintile, all days"] = pd.DataFrame(
        {"mean_bps": g.mean() * 1e4, "n": g.size(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(2)
    t = dd.groupby(["rq", "vrq"])["ex1"].mean().unstack() * 1e4
    out["next-day excess bps: rows day-return quintile, cols volume-ratio quintile"] = t.round(1)
    tn = dd.groupby(["rq", "vrq"])["ex1"].agg(lambda x: x.mean() / (x.std() / np.sqrt(len(x)))).unstack()
    out["t of same table"] = tn.round(2)
    # 3-day non-overlapping grid: past 5-day return quintile -> f3 excess, by regime
    gr = d[d["pos"] % 3 == 0].dropna(subset=["f3", "r5"]).copy()
    gr["ex3"] = gr["f3"] - gr.groupby("coin")["f3"].transform("mean")
    gr["reg"] = gr["trend"].astype(str) + " " + gr["agit"].astype(str)
    gr["r5q"] = pd.qcut(gr["r5"], 5, labels=False)
    t3 = gr.groupby(["reg", "r5q"])["ex3"].mean().unstack() * 1e4
    t3["n"] = gr.groupby("reg").size()
    out["3d excess bps by regime x past 5d return quintile (grid)"] = t3.round(0)
    g = gr.groupby("reg")["ex3"]
    out["3d excess by regime (grid)"] = pd.DataFrame(
        {"mean_bps": g.mean() * 1e4, "n": g.size(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(2)
    # first-of-month cases: f3 by volume ratio quintile and by regime
    fm = d[(d["dom"] == 1)].dropna(subset=["f3", "vr"]).copy()
    fm["ex3"] = fm["f3"] - fm["coin"].map(gr.groupby("coin")["f3"].mean())
    fm["vrq"] = pd.qcut(fm["vr"], 4, labels=False)
    g = fm.groupby("vrq")["ex3"]
    out["1st of month 3d excess by vol-ratio quartile"] = pd.DataFrame(
        {"mean_bps": g.mean() * 1e4, "n": g.size(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(2)
    fm["reg"] = fm["trend"].astype(str)
    g = fm.groupby("reg")["ex3"]
    out["1st of month 3d excess by trend"] = pd.DataFrame(
        {"mean_bps": g.mean() * 1e4, "n": g.size(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(2)
    g = fm.groupby("year")["ex3"]
    out["1st of month 3d excess by year"] = pd.DataFrame({"mean_bps": g.mean() * 1e4, "n": g.size()}).round(1)
    # volatility level: vol20 quintile vs next day excess
    dv = d.dropna(subset=["ex1", "vol20"]).copy()
    dv["vq"] = dv.groupby("coin")["vol20"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    g = dv.groupby("vq")["ex1"]
    out["next-day excess by own vol20 quintile"] = pd.DataFrame(
        {"mean_bps": g.mean() * 1e4, "n": g.size(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(2)
    return out

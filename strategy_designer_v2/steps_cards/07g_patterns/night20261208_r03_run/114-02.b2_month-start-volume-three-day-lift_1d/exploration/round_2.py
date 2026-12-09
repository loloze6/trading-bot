def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            df = pd.DataFrame(index=range(len(b)))
            df["coin"] = coin; df["win"] = w
            df["date"] = ts.dt.floor("D").values
            df["dom"] = ts.dt.day.values
            df["dim"] = ts.dt.days_in_month.values
            df["wd"] = ts.dt.weekday.values
            df["year"] = ts.dt.year.values
            df["r0"] = (c / c.shift(1) - 1).values
            df["f1"] = (c.shift(-1) / c - 1).values
            df["f3"] = (c.shift(-3) / c - 1).values
            mv = sum(v.shift(7 * k) for k in range(1, 13)) / 12
            df["vr"] = (v / mv).values
            df["vr_log"] = np.log(df["vr"].where(df["vr"] > 0))
            df["r5"] = (c / c.shift(5) - 1).values
            df["vol20"] = df["r0"].rolling(20).std().values
            df["trend"] = b["regime_trend"].astype(str).values
            df["agit"] = b["regime_agitation"].astype(str).values
            df["pos"] = np.arange(len(b))
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}

    def tab(x, col, by):
        g = x.groupby(by)[col]
        m = g.mean(); s = g.std(); n = g.size()
        return pd.DataFrame({"mean_bps": m * 1e4, "n": n, "t": m / (s / np.sqrt(n))}).round(2)

    def tab_dated(x, col, by):
        # cases of one date summed into one: mean per (group, date), t over dates
        y = x.groupby([by, "date"])[col].mean().reset_index()
        g = y.groupby(by)[col]
        m = g.mean(); s = g.std(); n = g.size()
        return pd.DataFrame({"mean_bps": m * 1e4, "dates": n, "t_dates": m / (s / np.sqrt(n))}).round(2)

    d["ex1"] = d["f1"] - d.groupby("coin")["f1"].transform("mean")
    d["rel"] = np.where(d["dom"] >= d["dim"] - 2, d["dom"] - d["dim"] - 1, d["dom"])
    d["relb"] = d["rel"].clip(-3, 8)
    x = d.dropna(subset=["ex1"])
    out["A next-day excess by day rel to turn (-1 last day), by date"] = tab_dated(x, "ex1", "relb")
    out["B next-day excess by weekday, by date"] = tab_dated(x, "ex1", "wd")
    # same-day return by rel (what the day itself earns)
    d["ex0"] = d["r0"] - d.groupby("coin")["r0"].transform("mean")
    out["C same-day excess return by day rel to turn, by date"] = tab_dated(d.dropna(subset=["ex0"]), "ex0", "relb")
    vv = d.dropna(subset=["vr_log"])
    out["D mean log volume ratio by day rel to turn"] = vv.groupby("relb")["vr_log"].agg(["mean", "size"]).round(3)

    dd = d.dropna(subset=["ex1", "vr_log", "r0"]).copy()
    dd["vrq"] = pd.qcut(dd["vr_log"], 5, labels=False)
    dd["rq"] = pd.qcut(dd["r0"], 5, labels=False)
    out["E next-day excess by volume-ratio quintile, by date"] = tab_dated(dd, "ex1", "vrq")
    out["F next-day excess bps rows day-return q, cols vol-ratio q"] = (dd.groupby(["rq", "vrq"])["ex1"].mean().unstack() * 1e4).round(1)
    out["G t of F"] = dd.groupby(["rq", "vrq"])["ex1"].agg(lambda s: s.mean() / (s.std() / np.sqrt(len(s)))).unstack().round(2)

    gr = d[d["pos"] % 3 == 0].dropna(subset=["f3", "r5"]).copy()
    gr["ex3"] = gr["f3"] - gr.groupby("coin")["f3"].transform("mean")
    gr["reg"] = gr["trend"] + " " + gr["agit"]
    gr["r5q"] = pd.qcut(gr["r5"], 5, labels=False)
    t3 = (gr.groupby(["reg", "r5q"])["ex3"].mean().unstack() * 1e4).round(0)
    t3["n"] = gr.groupby("reg").size()
    out["H 3d excess bps by regime x past 5d return quintile (grid)"] = t3
    out["I 3d excess by regime (grid), by date"] = tab_dated(gr, "ex3", "reg")

    fm = d[d["dom"] == 1].dropna(subset=["f3", "vr"]).copy()
    fm["ex3"] = fm["f3"] - fm["coin"].map(gr.groupby("coin")["f3"].mean())
    fm["vrq"] = pd.qcut(fm["vr"], 4, labels=False)
    out["J 1st of month 3d excess by vol-ratio quartile, by date"] = tab_dated(fm, "ex3", "vrq")
    fm["reg"] = fm["trend"] + " " + fm["agit"]
    out["K 1st of month 3d excess by regime"] = tab(fm, "ex3", "reg")
    out["L 1st of month 3d excess by year"] = tab(fm, "ex3", "year")

    dv = d.dropna(subset=["ex1", "vol20"]).copy()
    dv["vq"] = dv.groupby("coin")["vol20"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["M next-day excess by own vol20 quintile, by date"] = tab_dated(dv, "ex1", "vq")
    return out

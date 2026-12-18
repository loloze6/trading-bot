def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy()
            oc = [c for c in b.columns if c.startswith("other_close_")]
            r = b["close"].pct_change()
            orr = b[oc].astype(float).pct_change()
            mkt = orr.mean(axis=1, skipna=True)
            f1 = b["close"].shift(-1) / b["close"] - 1
            f3 = b["close"].shift(-3) / b["close"] - 1
            mk5 = (b[oc].astype(float) / b[oc].astype(float).shift(5) - 1).mean(axis=1)
            r5 = b["close"] / b["close"].shift(5) - 1
            d = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"].values, "r": r.values, "mkt": mkt.values,
                              "gap": (r - mkt).values, "f1": f1.values, "f3": f3.values,
                              "gap5": (r5 - mk5).values, "mk5": mk5.values,
                              "fc": b["forecast"].values, "pos": b["postRebalance_current_allocation"].values,
                              "tr": b["regime_trend"].values, "ag": b["regime_agitation"].values,
                              "pos3": (np.arange(len(b)) % 3 == 0)})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    mean_c = D.groupby("coin")["r"].mean()
    D["ex1"] = D["f1"] - D["coin"].map(mean_c)
    D["ex3"] = D["f3"] - 3 * D["coin"].map(mean_c)
    D["wd"] = pd.to_datetime(D["ts"]).dt.dayofweek
    D = D.dropna(subset=["mkt", "gap", "ex1"])

    def tstat(g, col="ex1"):
        s = g.groupby("ts")[col].sum()
        return pd.Series({"mean": g[col].mean(), "n": len(g), "days": len(s),
                          "t": s.sum() / np.sqrt((s ** 2).sum()) if len(s) > 1 else np.nan})

    out = {}
    D["mq"] = pd.qcut(D["mkt"], 5, labels=False)
    D["gq"] = pd.qcut(D["gap"], 5, labels=False)
    out["ex1 by market quintile"] = D.groupby("mq").apply(tstat)
    out["ex1 by gap quintile"] = D.groupby("gq").apply(tstat)
    out["ex1 mkt x gap quint mean"] = D.pivot_table(index="mq", columns="gq", values="ex1", aggfunc="mean")
    cases = D[(D["gap"] < 0) & (D["mkt"] < 0)]
    out["cases by trend/agitation"] = cases.groupby(["tr", "ag"]).apply(tstat)
    out["all days by trend/agitation, mkt quint0"] = D[D["mq"] == 0].groupby(["tr", "ag"]).apply(tstat)
    out["cases by weekday"] = cases.groupby("wd").apply(tstat)
    D3 = D[D["pos3"]].dropna(subset=["ex3"])
    D3["mq"] = pd.qcut(D3["mkt"], 5, labels=False)
    out["ex3 by market quintile (grid3)"] = D3.groupby("mq").apply(lambda g: tstat(g, "ex3"))
    D5 = D.dropna(subset=["gap5"]).copy()
    D5["g5q"] = pd.qcut(D5["gap5"], 5, labels=False)
    out["ex1 by 5d gap quintile"] = D5.groupby("g5q").apply(tstat)
    D5["m5q"] = pd.qcut(D5["mk5"], 5, labels=False)
    out["ex1 by 5d market quintile"] = D5.groupby("m5q").apply(tstat)
    # book daily by regime
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            x = d.copy(); x["coin"] = coin; x["w"] = w
            x["tr"] = b["regime_trend"].values[:len(x)] if len(b) == len(x) else np.nan
            x["ag"] = b["regime_agitation"].values[:len(x)] if len(b) == len(x) else np.nan
            x["tr"] = x["tr"].shift(1); x["ag"] = x["ag"].shift(1)
            dd.append(x)
    B = pd.concat(dd)
    out["book ret by prev regime (bps)"] = B.groupby(["tr", "ag"]).agg(book=("book_return", lambda s: s.mean() * 1e4),
                                                                       coin=("coin_return", lambda s: s.mean() * 1e4),
                                                                       n=("book_return", "count"))
    out["n rows"] = len(D)
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            others = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in b:
                    oc = pd.to_numeric(b[col], errors="coerce")
                    others.append(np.log(oc / oc.shift(1)))
            O = pd.concat(others, axis=1) if others else pd.DataFrame(index=b.index)
            omean = O.mean(axis=1)
            mkt = pd.concat([O, lr], axis=1).mean(axis=1)
            o5 = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in b:
                    oc = pd.to_numeric(b[col], errors="coerce")
                    o5.append(np.log(oc / oc.shift(5)))
            O5 = pd.concat(o5, axis=1).mean(axis=1) if o5 else np.nan
            lr5 = np.log(c / c.shift(5))
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "lr": lr, "rel1": lr - omean, "mkt1": mkt,
                "rel5": lr5 - O5, "mkt5": (lr5 + O5 * 1) / 2,
                "nxt1": c.shift(-1) / c - 1, "nxt5": c.shift(-5) / c - 1,
                "nxt3": c.shift(-3) / c - 1,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
                "alloc": b["postRebalance_current_allocation"].astype(float).values,
                "range": (b["high"] - b["low"]) / c,
            })
            d["regime"] = d["trend"].astype(str) + " " + d["agit"].astype(str)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift1 = D.groupby("coin")["nxt1"].mean()
    D["ex1"] = D["nxt1"] - D["coin"].map(drift1)
    g5 = D[D["pos"] % 5 == 0].copy()
    drift5 = g5.groupby("coin")["nxt5"].mean()
    g5["ex5"] = g5["nxt5"] - g5["coin"].map(drift5)
    g3 = D[D["pos"] % 3 == 0].copy()
    drift3 = g3.groupby("coin")["nxt3"].mean()
    g3["ex3"] = g3["nxt3"] - g3["coin"].map(drift3)

    def summ(df, by, col):
        def f(x):
            x = x.dropna()
            n = len(x)
            return pd.Series({"n": n, "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
        return df.groupby(by)[col].apply(f).unstack()

    out = {}
    D["mq"] = pd.qcut(D["mkt1"], 5, labels=False)
    D["rq"] = pd.qcut(D["rel1"], 5, labels=False)
    out["ex1 by market 1d quintile"] = summ(D, "mq", "ex1")
    out["ex1 by rel 1d quintile"] = summ(D, "rq", "ex1")
    out["ex1 by regime x mkt quintile (extremes)"] = summ(D[D["mq"].isin([0, 4])], ["regime", "mq"], "ex1")
    g5["r5q"] = pd.qcut(g5["rel5"], 5, labels=False)
    g5["m5q"] = pd.qcut(g5["mkt5"], 5, labels=False)
    out["ex5 by rel 5d quintile"] = summ(g5, "r5q", "ex5")
    out["ex5 by mkt 5d quintile"] = summ(g5, "m5q", "ex5")
    out["ex5 by regime x rel5 extremes"] = summ(g5[g5["r5q"].isin([0, 4])], ["regime", "r5q"], "ex5")
    g3["rq"] = pd.qcut(g3["rel1"], 5, labels=False)
    out["ex3 by rel1 quintile"] = summ(g3, "rq", "ex3")
    out["ex1 by weekday"] = summ(D, "wd", "ex1")
    out["ex1 by regime"] = summ(D, "regime", "ex1")
    D["volq"] = D.groupby("coin")["range"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["ex1 by range quintile"] = summ(D, "volq", "ex1")
    # book
    days = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            days.append(dd.assign(coin=coin, win=w))
    DD = pd.concat(days)
    out["book days n, mean bps, share nonzero"] = pd.Series({
        "n": DD["book_return"].notna().sum(), "mean_bps": 1e4 * DD["book_return"].mean(),
        "share_nonzero": (DD["book_return"].abs() > 1e-9).mean()})
    out["book return by window (bps sum)"] = (1e4 * DD.groupby("win")["book_return"].sum()).round(1)
    return out

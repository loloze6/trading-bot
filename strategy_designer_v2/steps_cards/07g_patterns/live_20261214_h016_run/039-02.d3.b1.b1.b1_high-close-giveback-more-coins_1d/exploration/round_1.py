def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            c = b["close"]; h = b["high"]; l = b["low"]
            rng = (h - l).replace(0, np.nan)
            b["clv"] = (c - l) / rng
            b["dist"] = (c - (h + l) / 2) / c * 100
            b["rngpct"] = rng / c * 100
            b["rngrel"] = b["rngpct"] / b["rngpct"].rolling(20, min_periods=10).mean()
            b["r1"] = c.pct_change() * 100
            b["r5"] = (c / c.shift(5) - 1) * 100
            b["r20"] = (c / c.shift(20) - 1) * 100
            b["hi20"] = (c / c.rolling(20, min_periods=10).max() - 1) * 100
            b["volrel"] = b["volume"] / b["volume"].rolling(20, min_periods=10).mean()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            for hz in (1, 3, 5):
                b[f"f{hz}"] = (c.shift(-hz) / c - 1) * 100
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # coin drift per horizon on grid
    drift = {}
    for hz in (1, 3, 5):
        g = df[df["pos"] % hz == 0]
        drift[hz] = g.groupby("coin")[f"f{hz}"].mean()
    for hz in (1, 3, 5):
        df[f"x{hz}"] = df[f"f{hz}"] - df["coin"].map(drift[hz])
    ca = df[(df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")]
    out = {"n_choppy_agitated_bars": len(ca), "coins_ca": ca["coin"].value_counts()}
    def tab(feat, hz, q=5):
        g = ca[ca["pos"] % hz == 0].dropna(subset=[feat, f"x{hz}"])
        g = g.assign(b=pd.qcut(g[feat], q, labels=False, duplicates="drop"))
        r = g.groupby("b")[f"x{hz}"].agg(["mean", "std", "count"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        r["feat_mean"] = g.groupby("b")[feat].mean()
        return r.round(3)
    for feat in ("dist", "clv", "r1", "r5", "r20", "rngrel", "hi20", "volrel"):
        for hz in (1, 5):
            out[f"{feat}_h{hz}"] = tab(feat, hz)
    g = ca.dropna(subset=["x1"])
    wd = g.groupby("wd")["x1"].agg(["mean", "std", "count"]); wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["count"]))
    out["weekday_h1"] = wd.round(3)
    # book on regime days
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w].copy()
            bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            last = bb.groupby("day")[["regime_trend", "regime_agitation", "postRebalance_current_allocation"]].last()
            d = d.copy(); d["day"] = pd.to_datetime(d["day"])
            d = d.merge(last, left_on="day", right_index=True, how="left")
            d["prev_ca"] = ((d["regime_trend"] == "choppy") & (d["regime_agitation"] == "agitated")).shift(1)
            d["year"] = d["day"].dt.year; d["coin"] = coin
            bk.append(d)
    bk = pd.concat(bk)
    bk = bk[bk["prev_ca"] == True]
    out["book_by_year"] = bk.groupby("year").agg(book=("book_return", "mean"), coin=("coin_return", "mean"), n=("book_return", "count")).round(5)
    return out

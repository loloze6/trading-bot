def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "past20": c / c.shift(20) - 1, "past10": c / c.shift(10) - 1,
                "r1": r1, "vol20": r1.rolling(20).std(),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            f["z1"] = f["r1"] / f["vol20"].shift(1)
            f["gain"] = f["alloc"] * (c.shift(-1) / c - 1)
            for h in (5, 10, 20):
                f[f"fw{h}"] = c.shift(-h) / c - 1
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    res = {}
    def dayt(x, col="ex"):
        s = x.groupby("day")[col].sum()
        n = x.groupby("day")[col].count()
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(x)
        return m / se if se > 0 else np.nan, x["day"].nunique()
    tab = []
    for h in (5, 10, 20):
        g = d[(d["pos"] % h == 0) & d[f"fw{h}"].notna()].copy()
        drift = g.groupby("coin")[f"fw{h}"].mean(); g["ex"] = g[f"fw{h}"] - g["coin"].map(drift)
        ca = g[g["ca"] & g["past20"].notna()]
        for lab, sub in [("down20", ca[ca["past20"] < 0]), ("up20", ca[ca["past20"] >= 0])]:
            t, nd = dayt(sub)
            tab.append([h, lab, len(sub), nd, round(sub["ex"].mean(), 4), round(sub[f"fw{h}"].mean(), 4), round(t, 2)])
        # graded: slope of ex on past20 scaled by vol20*sqrt20
        ca = ca.assign(sc=ca["past20"] / (ca["vol20"] * np.sqrt(20))).dropna(subset=["sc"])
        sl = stats.linregress(ca["sc"], ca["ex"])
        tab.append([h, "slope_scaled", len(ca), ca["day"].nunique(), round(sl.slope, 4), round(sl.rvalue, 3), round(sl.slope / sl.stderr, 2)])
        # down20 by year
        if h == 10:
            dd = g[g["ca"] & (g["past20"] < 0)]
            res["h10_down20_by_year"] = dd.groupby("year")["ex"].agg(["count", "mean"]).round(4)
            res["h10_down20_by_coin"] = dd.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
            uu = g[g["ca"] & (g["past20"] >= 0)]
            res["h10_up20_by_year"] = uu.groupby("year")["ex"].agg(["count", "mean"]).round(4)
    res["past20_split"] = pd.DataFrame(tab, columns=["h", "group", "n", "days", "mean_ex", "mean_raw_or_slope", "t"])
    # next-day after big daily moves in CA
    ca1 = d[d["ca"] & d["z1"].notna()].copy()
    ca1["nx"] = ca1["r1"].groupby([ca1["coin"], ca1["win"]]).shift(-1)
    ca1["zq"] = pd.qcut(ca1["z1"], 5, labels=False)
    res["ca_next1_by_z1_quint"] = ca1.groupby("zq")["fw5"].agg(["count", "mean"]).round(4)
    # book gain in CA by past20 sign
    inpos = d[d["ca"] & (d["alloc"] != 0)]
    res["book_gain_bps_by_past20sign"] = inpos.groupby(inpos["past20"] < 0)["gain"].agg(["count", "mean"]).mul([1, 1e4]).round(2)
    return res

def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        grid_all = []
        parts = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            b["r1"] = c.pct_change()
            b["vr"] = v / v.shift(1).rolling(30, min_periods=30).mean()
            b["r6"] = c.shift(-6) / c - 1
            b["r6p"] = c / c.shift(6) - 1
            b["r36p"] = c / c.shift(36) - 1
            b["absr1_rel"] = b["r1"].abs() / b["r1"].abs().shift(1).rolling(60, min_periods=30).mean()
            g = b.iloc[::6].copy()
            g["coin"] = coin; g["win"] = w
            parts.append(g)
        g = pd.concat(parts)
        drift = g["r6"].mean()
        g["ex"] = g["r6"] - drift
        rows.append(g)
    G = pd.concat(rows).dropna(subset=["ex", "vr", "r1"])
    ts = pd.to_datetime(G["timestamp"])
    G["day"] = ts.dt.floor("D"); G["hour"] = ts.dt.hour; G["wd"] = ts.dt.weekday
    G["year"] = ts.dt.year

    def summ(df, key):
        out = []
        for k, s in df.groupby(key, observed=True):
            d = s.groupby("day")["ex"].sum()
            n = len(s); nd = len(d)
            m = s["ex"].mean()
            se = np.sqrt(nd / (nd - 1) * ((d - d.mean() * 0) ** 2).sum() - 0) / n if nd > 1 else np.nan
            # cluster SE of mean: sqrt(sum_day (sum dev)^2)/n
            dev = (s["ex"] - m).groupby(s["day"]).sum()
            se = np.sqrt(nd / (nd - 1) * (dev ** 2).sum()) / n if nd > 1 else np.nan
            out.append({"key": str(k), "n": n, "days": nd, "mean_ex_%": round(100 * m, 3), "t": round(m / se, 2) if se else np.nan})
        return pd.DataFrame(out)

    G["dir"] = np.where(G["r1"] > 0, "up", "down")
    G["vrb"] = pd.cut(G["vr"], [0, 0.5, 0.8, 1.2, 2, 3, 5, 1e9])
    res = {}
    res["ex by dir x volratio"] = summ(G, ["dir", "vrb"])
    H = G[(G["vr"] >= 2)]
    res["heavy bars by dir x trend"] = summ(H, ["dir", "regime_trend"])
    res["heavy up by agitation"] = summ(H[H["dir"] == "up"], ["regime_agitation"])
    G["r1q"] = pd.qcut(G["r1"] / G.groupby("coin")["r1"].transform("std"), 10, labels=False)
    res["ex by 1-bar ret decile (scaled)"] = summ(G, ["r1q"])
    G["r36q"] = pd.qcut(G["r36p"] / G.groupby("coin")["r36p"].transform("std"), 5, labels=False)
    res["ex by 6-day ret quintile x trend"] = summ(G.dropna(subset=["r36q"]), ["regime_trend", "r36q"])
    res["ex by hour"] = summ(G, ["hour"])
    res["ex by weekday"] = summ(G, ["wd"])
    res["heavy up by year"] = summ(H[H["dir"] == "up"], ["year"])
    # book daily by regime
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day")[["regime_trend", "regime_agitation"]].last().reset_index()
            d = d.copy(); d["day"] = pd.to_datetime(d["day"])
            d = d.merge(last, on="day", how="left")
            d["rt"] = d["regime_trend"].shift(1); d["ra"] = d["regime_agitation"].shift(1)
            d["coin"] = coin
            dd.append(d)
    D = pd.concat(dd).dropna(subset=["book_return"])
    res["book vs coin daily by prev regime (bps)"] = D.groupby(["rt", "ra"]).agg(
        n=("book_return", "size"), book=("book_return", lambda x: round(1e4 * x.mean(), 2)),
        coin=("coin_return", lambda x: round(1e4 * x.mean(), 2))).reset_index()
    return res

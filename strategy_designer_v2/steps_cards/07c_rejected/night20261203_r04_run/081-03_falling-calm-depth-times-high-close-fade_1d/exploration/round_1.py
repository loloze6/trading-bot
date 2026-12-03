def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["loc"] = (b["close"] - b["low"]) / rng
            b["ret60"] = b["close"] / b["close"].shift(60) - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["dayret"] = b["close"] / b["close"].shift(1) - 1
            b["wide"] = (b["high"] - b["low"]) / b["close"]
            b["fc"] = b["forecast"]
            b["pos"] = np.arange(len(b))
            for h in [1, 2, 3, 5]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # drift per coin per h on non-overlapping grid, all bars
    drift = {}
    for h in [1, 2, 3, 5]:
        g = df[(df["pos"] % h == 0)]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in [1, 2, 3, 5]:
        df[f"u{h}"] = df[f"f{h}"] - df["coin"].map(drift[h])
    fc = df[(df["regime_trend"] == "falling") & (df["regime_agitation"] == "calm")].copy()
    out["n falling calm bars"] = len(fc)
    out["share of bars falling calm"] = len(fc) / len(df)

    def tday(s, sub, col):
        x = sub.dropna(subset=[col])
        d = x.groupby("day")[col].sum()
        n = x.groupby("day")[col].size()
        m = x[col].mean()
        # cluster t
        dev = (x[col] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(x)
        return m, (m / se if se > 0 else np.nan), len(x), x["day"].nunique()

    # by loc quintile, horizons
    fc["locq"] = pd.cut(fc["loc"], [0, .2, .4, .6, .8, 1.0001], include_lowest=True, labels=False)
    tab = []
    for h in [1, 2, 3, 5]:
        sub = fc[fc["pos"] % h == 0]
        for q, g in sub.groupby("locq"):
            m, t, n, nd = tday(None, g, f"u{h}")
            tab.append({"h": h, "locq": q, "mean_unusual_pct": m * 100, "t": t, "n": n})
    out["unusual move (raw, + = rise) by close location quintile and horizon, falling calm"] = pd.DataFrame(tab)

    # high close half: by depth of 60d decline tercile
    hi = fc[fc["loc"] >= 0.5].copy()
    hi["depthq"] = pd.qcut(hi["ret60"], 3, labels=["deep", "mid", "shallow"])
    tab = []
    for h in [1, 3, 5]:
        sub = hi[hi["pos"] % h == 0]
        for q, g in sub.groupby("depthq"):
            m, t, n, nd = tday(None, g, f"u{h}")
            tab.append({"h": h, "depth": q, "mean_unusual_pct": m * 100, "t": t, "n": n})
    out["high close: unusual move by 60d decline tercile"] = pd.DataFrame(tab)

    # high close by same-day return sign and by width
    tab = []
    sub = hi
    for name, g in [("up day", sub[sub["dayret"] > 0]), ("down day", sub[sub["dayret"] <= 0])]:
        for h in [1, 3]:
            gg = g[g["pos"] % h == 0]
            m, t, n, nd = tday(None, gg, f"u{h}")
            tab.append({"grp": name, "h": h, "mean_pct": m * 100, "t": t, "n": n})
    lo = fc[fc["loc"] < 0.5]
    for name, g in [("low close up day", lo[lo["dayret"] > 0]), ("low close down day", lo[lo["dayret"] <= 0])]:
        for h in [1, 3]:
            gg = g[g["pos"] % h == 0]
            m, t, n, nd = tday(None, gg, f"u{h}")
            tab.append({"grp": name, "h": h, "mean_pct": m * 100, "t": t, "n": n})
    out["by same-day direction"] = pd.DataFrame(tab)

    # by coin, high close h1
    tab = []
    for c, g in hi.groupby("coin"):
        m, t, n, nd = tday(None, g, "u1")
        tab.append({"coin": c, "mean_pct": m * 100, "t": t, "n": n})
    out["high close h1 by coin"] = pd.DataFrame(tab)
    tab = []
    for y, g in hi.groupby("year"):
        m, t, n, nd = tday(None, g, "u1")
        tab.append({"year": y, "mean_pct": m * 100, "t": t, "n": n})
    out["high close h1 by year"] = pd.DataFrame(tab)
    # correlation of 1d unusual with loc, ret60, dayret, ret20 in falling calm
    x = fc.dropna(subset=["u1", "loc", "ret60", "dayret", "ret20"])
    out["spearman u1 vs features (falling calm)"] = pd.Series({k: stats.spearmanr(x[k], x["u1"])[0] for k in ["loc", "ret60", "ret20", "dayret", "wide"]})
    x3 = fc[fc["pos"] % 3 == 0].dropna(subset=["u3", "loc", "ret60", "dayret", "ret20"])
    out["spearman u3 vs features (falling calm, grid3)"] = pd.Series({k: stats.spearmanr(x3[k], x3["u3"])[0] for k in ["loc", "ret60", "ret20", "dayret", "wide"]})
    out["n grid3"] = len(x3)
    # ret20 terciles in falling calm, h=5
    tab = []
    for h in [1, 3, 5]:
        sub = fc[fc["pos"] % h == 0].dropna(subset=["ret20"]).copy()
        sub["q"] = pd.qcut(sub["ret20"], 3, labels=["deep", "mid", "up"])
        for q, g in sub.groupby("q"):
            m, t, n, nd = tday(None, g, f"u{h}")
            tab.append({"h": h, "ret20q": q, "mean_pct": m * 100, "t": t, "n": n})
    out["falling calm: unusual move by 20d return tercile"] = pd.DataFrame(tab)
    return out

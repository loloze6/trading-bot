def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    base = {}
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allret += list(c[idx + H] / c[idx] - 1)
        base[coin] = np.mean(allret)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            f = pd.DataFrame({
                "r20": c / c.shift(20) - 1,
                "r40": c / c.shift(40) - 1,
                "r15": c / c.shift(15) - 1,
                "vol20": c.pct_change().rolling(20).std(),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            f["fwd"] = c.shift(-H) / c - 1
            f["fwd10"] = c.shift(-10) / c - 1
            f["reg"] = b["regime_trend"] + " " + b["regime_agitation"]
            f["pos"] = np.arange(len(b)); f["coin"] = coin; f["win"] = w
            f = f[(f["pos"] % H == 0) & f["fwd"].notna()]
            f["ex"] = f["fwd"] - base[coin]
            f["sc"] = f["r20"] / (f["vol20"] * np.sqrt(20))
            rows.append(f)
    d = pd.concat(rows)
    ca = d[d["reg"] == "choppy agitated"].dropna(subset=["r20", "sc"]).copy()
    res = {}

    def slope_t(x, col):
        x = x.dropna(subset=[col, "ex"]).copy()
        z = (x[col] - x[col].mean()) / x[col].std()
        y = x["ex"] - x["ex"].mean()
        bta = (z * y).sum() / (z ** 2).sum()
        e = y - bta * z
        g = (z * e).groupby(x["day"]).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / (z ** 2).sum()
        return bta, bta / se, len(x), G

    out = []
    for col in ["r15", "r20", "r40", "sc"]:
        bta, t, n, G = slope_t(ca, col)
        out.append({"signal": col, "slope_%_per_sd": 100 * bta, "t_day": t, "n": n, "days": G})
    res["slope_full"] = pd.DataFrame(out)
    # winsorised r20 rank slope
    ca["r20rank"] = ca["r20"].rank(pct=True)
    bta, t, n, G = slope_t(ca, "r20rank")
    res["slope_r20rank"] = pd.DataFrame([{"slope_%": 100 * bta, "t": t, "n": n, "days": G}])
    # leave one window out
    lo = []
    for w in sorted(ca["win"].unique()):
        bta, t, n, G = slope_t(ca[ca["win"] != w], "r20rank")
        lo.append({"left_out": w, "n_out": (ca["win"] == w).sum(), "slope_%": 100 * bta, "t": t})
    res["loo_r20rank"] = pd.DataFrame(lo)
    # tercile means
    ca["t3"] = pd.qcut(ca["r20"], 3, labels=["low", "mid", "high"])
    res["r20_terciles"] = ca.groupby("t3")[["r20", "ex"]].agg(["count", "mean"])
    # other regimes for comparison
    oth = []
    for rg, x in d.dropna(subset=["r20"]).groupby("reg"):
        if len(x) < 40: continue
        x = x.copy(); x["rk"] = x["r20"].rank(pct=True)
        bta, t, n, G = slope_t(x, "rk")
        oth.append({"reg": rg, "slope_%": 100 * bta, "t": t, "n": n})
    res["r20rank_slope_by_regime"] = pd.DataFrame(oth)
    return res

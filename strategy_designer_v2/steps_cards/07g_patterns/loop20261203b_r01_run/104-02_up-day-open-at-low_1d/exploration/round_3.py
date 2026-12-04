def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            if n < 12:
                continue
            c = b["close"].values; o = b["open"].values; hi = b["high"].values; lo = b["low"].values
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n),
                               "ca": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values,
                               "up": c > o, "day": ts.dt.floor("D").values, "year": ts.dt.year.values})
            for L in (7, 10, 14):
                h = pd.Series(hi).rolling(L, min_periods=max(3, L//2)).max().values
                l = pd.Series(lo).rolling(L, min_periods=max(3, L//2)).min().values
                df[f"pos{L}"] = (c - l) / np.where(h - l > 0, h - l, np.nan)
            for H in (1, 3, 5):
                f = np.full(n, np.nan); f[:n-H] = c[H:] / c[:n-H] - 1
                df[f"fwd{H}"] = f
            df["alloc"] = b["postRebalance_current_allocation"].values
            df["fc"] = b["forecast"].values
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    res = {}
    def prep(H, off):
        dd = d.copy()
        dd["grid"] = (dd["pos"] - off) % H == 0
        g = dd[(dd["pos"] % H == 0) & dd[f"fwd{H}"].notna()]
        dd["ex"] = dd[f"fwd{H}"] - dd["coin"].map(g.groupby("coin")[f"fwd{H}"].mean())
        dd["exz"] = dd["ex"] / dd["coin"].map(g.groupby("coin")[f"fwd{H}"].std())
        return dd[dd.ca & dd.grid & dd.ex.notna()]
    def clslope(s, x):
        s = s[[x, "exz", "day"]].dropna()
        X = s[x].values - s[x].mean(); y = s["exz"].values
        b1 = (X * y).sum() / (X * X).sum()
        e = y - y.mean() - b1 * X
        sc = pd.Series(X * e).groupby(s["day"].values).sum()
        G = len(sc)
        se = np.sqrt(G / (G - 1) * (sc ** 2).sum()) / (X * X).sum()
        return round(b1, 3), round(b1 / se, 2), len(s), G
    tab = []
    for H in (1, 3, 5):
        for off in range(H if H > 1 else 1):
            ca = prep(H, off)
            for x in ("pos7", "pos10", "pos14"):
                for nm, sub in (("all", ca), ("down", ca[~ca.up]), ("up", ca[ca.up])):
                    b1, t, n, G = clslope(sub, x)
                    tab.append({"H": H, "off": off, "x": x, "set": nm, "slope": b1, "t": t, "n": n, "days": G})
    res["pos slopes by horizon, grid offset"] = pd.DataFrame(tab).query("x=='pos10' or set=='all'").reset_index(drop=True)
    ca = prep(3, 0)
    ca["half"] = np.where(ca["year"] <= 2019, "to2019", "2020on")
    res["pos10 slope by half"] = pd.DataFrame({h: clslope(ca[ca.half == h], "pos10") for h in ["to2019", "2020on"]}, index=["slope", "t", "n", "days"])
    ca["t3"] = pd.qcut(ca["pos10"].rank(method="first"), 3, labels=False)
    res["pos10 tercile: share held, mean fc"] = ca.groupby("t3").agg(held=("alloc", lambda a: (a.abs() > 0).mean()), fc=("fc", "mean"), ex=("ex", "mean")).round(4)
    return res

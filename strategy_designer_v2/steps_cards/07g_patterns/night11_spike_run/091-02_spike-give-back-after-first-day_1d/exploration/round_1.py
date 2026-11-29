def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); o = b["open"].astype(float)
            hi = b["high"].astype(float); lo = b["low"].astype(float); v = b["volume"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd.shift(0)
            rng = (hi - lo).replace(0, np.nan)
            clv = (c - lo) / rng
            volz = np.log(v.replace(0, np.nan)) - np.log(v.replace(0, np.nan)).rolling(30, min_periods=20).mean()
            ret20 = c / c.shift(20) - 1
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "z": z, "r": r, "clv": clv,
                              "volz": volz, "ret20": ret20, "regime": b["regime"].astype(str),
                              "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                              "alloc": b["postRebalance_current_allocation"].astype(float), "fc": b["forecast"].astype(float)})
            for h in (1, 3, 5):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["f1_3"] = c.shift(-4) / c.shift(-1) - 1  # day after next to t+4 (idea's leg)
            d["usd3"] = np.nan
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["falling"] = D["regime"] != "chop"
    out = {}
    # drift per coin, h=3 grid
    def grid(df, h):
        return df[df["pos"] % h == 0]
    drift = {}
    for h in (1, 3, 5):
        g = grid(D, h)
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    def tab(df, key, h, col=None):
        col = col or f"f{h}"
        g = grid(df, h).dropna(subset=[col, key]).copy()
        g["u"] = g[col] - g["coin"].map(drift[h] if col == f"f{h}" else drift[3])
        res = g.groupby(key)["u"].agg(["count", "mean", "std"])
        res["t"] = res["mean"] / (res["std"] / np.sqrt(res["count"]))
        return res.round(5)
    D["zbin"] = pd.cut(D["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])
    for h in (1, 3, 5):
        out[f"falling: unusual fwd {h}d by z of day"] = tab(D[D["falling"]], "zbin", h)
    out["notfalling: unusual fwd 3d by z"] = tab(D[~D["falling"]], "zbin", 3)
    # rise day close location in falling, z>1
    F = D[D["falling"] & (D["z"] > 1)].copy()
    F["clvbin"] = pd.cut(F["clv"], [0, 0.5, 0.8, 1.01])
    out["falling z>1: fwd3 by close location"] = tab(F, "clvbin", 3)
    F["volbin"] = pd.cut(F["volz"], [-np.inf, 0, 0.5, np.inf])
    out["falling z>1: fwd3 by volume"] = tab(F, "volbin", 3)
    # weekday in falling and overall
    out["falling: fwd1 by weekday"] = tab(D[D["falling"]], "wd", 1)
    out["all: fwd1 by weekday"] = tab(D, "wd", 1)
    # 20d return bins in falling (depth)
    D["r20bin"] = pd.qcut(D["ret20"], 5)
    out["falling: fwd5 by 20d return quintile"] = tab(D[D["falling"]], "r20bin", 5)
    out["notfalling: fwd5 by 20d return quintile"] = tab(D[~D["falling"]], "r20bin", 5)
    # by year falling share
    # book: days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["w"] = w; dd.append(x)
    DD = pd.concat(dd, ignore_index=True)
    DD["year"] = pd.to_datetime(DD["day"]).dt.year
    out["book mean daily return by year"] = DD.groupby("year")[["book_return", "coin_return"]].mean().round(5)
    out["book by window"] = DD.groupby("w")["book_return"].agg(["count", "mean"]).round(5)
    out["share falling bars"] = float(D["falling"].mean())
    return out

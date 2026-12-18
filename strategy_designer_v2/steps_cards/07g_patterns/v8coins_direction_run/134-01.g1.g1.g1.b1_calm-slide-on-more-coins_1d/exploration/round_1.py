def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    coinmean = {}
    for coin, wins in data["bars"].items():
        grid_rets = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            for i in range(0, n - H, H):
                grid_rets.append(c[i + H] / c[i] - 1)
        coinmean[coin] = np.mean(grid_rets) if grid_rets else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=20).std()
            z = r / sd
            z2 = z.shift(2)
            slide = (c / c.shift(2) - 1) / (sd * np.sqrt(2))
            z2d = (c / c.shift(2) - 1) / (sd.shift(2) * np.sqrt(2))
            r5 = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            fwd = c.shift(-H) / c - 1
            fwd3 = c.shift(-3) / c - 1
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "z": z, "z2": z2, "slide": slide, "r5": r5,
                "fwd": fwd, "fwd3": fwd3,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
            })
            df["ex"] = df["fwd"] - coinmean[coin]
            df["cell"] = df["pos"] // H
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A = A[A["trend"] != "unknown"]
    A = A[A["agit"] != "unknown"]
    A["reg"] = A["trend"] + " " + A["agit"]

    def summ(d, col="ex", sign=1.0):
        d = d.dropna(subset=[col])
        if len(d) < 3:
            return pd.Series({"cases": len(d), "days": d["day"].nunique() if len(d) else 0, "mean": np.nan, "t": np.nan})
        # one per grid cell per coin-window
        d = d.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
        v = sign * d[col]
        g = (v - v.mean()).groupby(d["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / len(v) if len(v) > 1 else np.nan
        return pd.Series({"cases": len(v), "days": d["day"].nunique(), "mean": v.mean(), "t": v.mean() / se if se else np.nan})

    out = {}
    # 1. sharp fall then slide vs bounce, by regime (short sign: positive = fall)
    E = A[A["z2"] <= -2].copy()
    E["kind"] = np.where(E["slide"] < 0, "slide", "bounce")
    t1 = E.groupby(["reg", "kind"]).apply(lambda d: summ(d, sign=-1.0))
    out["sharp fall t-2: short excess 10d by regime and slide/bounce"] = t1
    # 2. two-day slide without sharp fall, calm
    N = A[(A["z2"] > -2) & (A["slide"] <= -1)]
    out["no sharp fall, 2d slide <= -1 sd: short excess by regime"] = N.groupby("reg").apply(lambda d: summ(d, sign=-1.0))
    # 3. sharp one-day moves today by regime (both directions), 10d excess signed raw
    A["zb"] = pd.cut(A["z"], [-99, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 99])
    out["today z bin x agitation: 10d excess (raw)"] = A.groupby(["agit", "zb"], observed=True).apply(lambda d: summ(d))
    # 4. 5-day scaled return bins by regime trend in agitated choppy
    A["r5b"] = pd.cut(A["r5"], [-99, -2, -1, 0, 1, 2, 99])
    out["choppy agitated: 5d scaled return bin -> 10d excess"] = A[A["reg"] == "choppy agitated"].groupby("r5b", observed=True).apply(lambda d: summ(d))
    out["rising agitated: 5d scaled return bin -> 10d excess"] = A[A["reg"] == "rising agitated"].groupby("r5b", observed=True).apply(lambda d: summ(d))
    out["regime counts days"] = A.groupby("reg").size()
    return out

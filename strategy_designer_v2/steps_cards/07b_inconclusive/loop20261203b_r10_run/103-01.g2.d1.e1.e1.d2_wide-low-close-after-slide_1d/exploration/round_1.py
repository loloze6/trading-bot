def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = {h: [] for h in (1, 2, 3, 5, 10)}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values
            n = len(b)
            rng = pd.Series(hi - lo)
            base = rng.shift(1).rolling(20).mean().values
            for h in allret:
                for i in range(0, n - h, h):
                    allret[h].append((coin, c[i + h] / c[i] - 1))
            for i in range(0, n, 2):
                if i < 10 or np.isnan(base[i]) or base[i] <= 0:
                    continue
                r10 = c[i] / c[i - 10] - 1
                cc = b["regime_trend"].iat[i] == "choppy" and b["regime_agitation"].iat[i] == "calm"
                if not cc:
                    continue
                d = {"coin": coin, "win": w, "year": pd.Timestamp(b["timestamp"].iat[i]).year,
                     "r10": r10, "width": (hi[i] - lo[i]) / base[i],
                     "loc": (hi[i] - c[i]) / (hi[i] - lo[i]) if hi[i] > lo[i] else np.nan,
                     "sig": (hi[i] - c[i]) / base[i], "dayret": c[i] / c[i - 1] - 1 if i > 0 else np.nan,
                     "fc": b["forecast"].iat[i], "day": str(b["timestamp"].iat[i])[:10]}
                for h in (1, 2, 3, 5, 10):
                    d[f"r{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    drift = {}
    for h, lst in allret.items():
        t = pd.DataFrame(lst, columns=["coin", "r"])
        drift[h] = t.groupby("coin")["r"].mean()
    for h in (1, 2, 3, 5, 10):
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(drift[h])
    out = {}
    out["n_choppy_calm_grid"] = len(df)

    def slope_t(sub, x, y):
        s = sub[[x, y]].dropna()
        if len(s) < 10:
            return (len(s), np.nan, np.nan)
        r = stats.linregress(s[x], s[y])
        return (len(s), r.slope, r.slope / r.stderr)

    res = []
    for cond, sub in [("fall10", df[df.r10 < 0]), ("rise10", df[df.r10 >= 0]), ("all", df)]:
        for x in ("sig", "width", "loc"):
            for h in (1, 2, 3, 5, 10):
                nn, sl, t = slope_t(sub, x, f"x{h}")
                res.append({"cond": cond, "x": x, "h": h, "n": nn, "slope": sl, "t": t,
                            "mean_x": sub[f"x{h}"].mean()})
    out["slopes"] = pd.DataFrame(res)
    f = df[df.r10 < 0].copy()
    f["wq"] = pd.qcut(f["width"], 4, labels=False, duplicates="drop")
    out["fall_by_width_q"] = f.groupby("wq")[["x2", "x5", "x10", "width"]].agg(["mean", "count"])
    f["sq"] = pd.qcut(f["sig"], 4, labels=False, duplicates="drop")
    out["fall_by_sig_q"] = f.groupby("sq")[["x2", "x5", "x10"]].mean()
    out["fall_by_coin"] = f.groupby("coin")[["x2", "x5", "x10"]].agg(["mean", "count"])
    out["fall_by_year"] = f.groupby("year")[["x2", "x5"]].agg(["mean", "count"])
    a = df.copy()
    a["wq"] = pd.qcut(a["width"], 4, labels=False, duplicates="drop")
    out["all_by_width_q"] = a.groupby("wq")[["x2", "x5", "x10"]].mean()
    a["downday"] = a["dayret"] < 0
    out["all_by_downday_width"] = a.groupby(["downday", "wq"])[["x2", "x5"]].mean()
    return out

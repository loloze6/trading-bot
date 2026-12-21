import numpy as np, pandas as pd

def _ct(x, days):
    x = pd.Series(np.asarray(x, float)); d = pd.Series(np.asarray(days))
    m = x.notna(); x = x[m]; d = d[m]
    n = len(x)
    if n < 5: return (np.nan, np.nan, n, 0)
    mu = x.mean(); s = (x - mu).groupby(d.values).sum()
    D = len(s)
    se = np.sqrt((s**2).sum() * D / max(D-1,1)) / n
    return (mu, mu/se if se > 0 else np.nan, n, D)

def _frame(data, h, off=0):
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r3 = c / c.shift(3) - 1
            r1 = c / c.shift(1) - 1
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            O3 = O / O.shift(3) - 1
            valid = O3.notna().sum(axis=1)
            down = (O3 < 0).sum(axis=1) / valid.replace(0, np.nan)
            omean = O3.mean(axis=1)
            vol = r1.rolling(30, min_periods=15).std()
            fwd = c.shift(-h) / c - 1
            ofwd = (O.shift(-h) / O - 1).mean(axis=1)
            idx = np.arange(off, len(b), h)
            ts = pd.to_datetime(b["timestamp"].values[idx])
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"].values[idx],
                               "year": ts.year, "r3": r3.values[idx], "down": down.values[idx],
                               "omean": omean.values[idx], "vol": vol.values[idx],
                               "fwd": fwd.values[idx], "ofwd": ofwd.values[idx],
                               "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx]})
            rows.append(df)
    f = pd.concat(rows, ignore_index=True)
    f = f[f["fwd"].notna() & f["r3"].notna() & f["down"].notna()]
    f["ex"] = f["fwd"] - f.groupby("coin")["fwd"].transform("mean")
    f["oex"] = f["ofwd"] - f["ofwd"].mean()
    f["relfwd"] = f["fwd"] - f["ofwd"]
    return f

def _tab(f, by, col="ex"):
    out = []
    for k, g in f.groupby(by):
        mu, t, n, D = _ct(g[col], g["ts"])
        out.append(pd.Series({"mean%": 100*mu, "t": t, "n": n, "days": D}, name=k))
    return pd.DataFrame(out)

def explore(data):
    res = {}
    f = _frame(data, 5)
    bf = f[(f["r3"] < 0) & (f["down"] > 0.66)].copy()
    res["broadfall_by_year"] = _tab(bf, ["year"])
    res["broadfall_by_agit"] = _tab(bf, ["agit"])
    res["broadfall_by_coin"] = _tab(bf, ["coin"])
    res["broadfall_others_fwd"] = _tab(bf.assign(g="all"), ["g"], "oex")
    res["broadfall_relfwd"] = _tab(bf.assign(g="all"), ["g"], "relfwd")
    fell = f[f["r3"] < 0].copy()
    fell["dq"] = pd.cut(fell["down"], [-0.01, 0.2, 0.4, 0.6, 0.8, 0.95, 1.0])
    res["fell_by_downshare"] = _tab(fell, ["dq"])
    x = fell[["down", "ex"]].dropna()
    sl, ic, r, p, se = __import__("scipy").stats.linregress(x["down"], x["ex"])
    res["fell_slope_ex_on_down"] = pd.Series({"slope%": 100*sl, "t_naive": sl/se, "n": len(x)})
    fell["depth"] = pd.qcut(fell["r3"] / fell["vol"], 3, labels=["deep", "mid", "shallow"])
    res["fell_down>0.66_by_depth"] = _tab(fell[fell["down"] > 0.66], ["depth"])
    rows = []
    for off in range(5):
        g = _frame(data, 5, off)
        g = g[(g["r3"] < 0) & (g["down"] > 0.66)]
        mu, t, n, D = _ct(g["ex"], g["ts"])
        rows.append(pd.Series({"mean%": 100*mu, "t": t, "n": n, "days": D}, name=f"off{off}"))
    res["broadfall_grid_offsets"] = pd.DataFrame(rows)
    rows = []
    for off in range(5):
        g = _frame(data, 5, off)
        g = g[(g["r3"] < 0) & (g["down"] > 0.33) & (g["down"] <= 0.66) & (g["trend"] == "falling")]
        mu, t, n, D = _ct(g["ex"], g["ts"])
        rows.append(pd.Series({"mean%": 100*mu, "t": t, "n": n, "days": D}, name=f"off{off}"))
    res["falling_splitfall_grid_offsets"] = pd.DataFrame(rows)
    # book: days in position vs largest gains/losses
    d = []
    for coin, ws in data["days"].items():
        for w, dd in ws.items():
            d.append(dd.assign(coin=coin, w=w))
    D = pd.concat(d)
    D = D[D["book_return"].notna() & (D["book_return"] != 0)]
    D["year"] = pd.to_datetime(D["day"]).dt.year
    res["book_active_days_by_year"] = D.groupby("year")["book_return"].agg(["count", "mean", "std"]).assign(mean_bps=lambda z: z["mean"]*1e4)
    return res

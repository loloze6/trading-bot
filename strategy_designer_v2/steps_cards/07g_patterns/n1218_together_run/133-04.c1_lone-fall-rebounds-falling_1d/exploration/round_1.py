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

def _frame(data, h):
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
            idx = np.arange(0, len(b), h)
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"].values[idx],
                               "r3": r3.values[idx], "down": down.values[idx], "omean": omean.values[idx],
                               "vol": vol.values[idx], "fwd": fwd.values[idx], "ofwd": ofwd.values[idx],
                               "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx],
                               "fc": b["forecast"].values[idx]})
            rows.append(df)
    f = pd.concat(rows, ignore_index=True)
    f = f[f["fwd"].notna()]
    f["ex"] = f["fwd"] - f.groupby("coin")["fwd"].transform("mean")
    f["rel3"] = f["r3"] - f["omean"]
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
    for h in (5, 1):
        f = _frame(data, h)
        f = f[f["r3"].notna() & f["down"].notna()]
        f["breadth"] = pd.cut(f["down"], [-0.01, 0.34, 0.66, 1.0], labels=["few_down", "split", "most_down"])
        f["move"] = np.where(f["r3"] < 0, "coin_fell", "coin_rose")
        f["size"] = pd.qcut(f["r3"].abs() / f["vol"], 2, labels=["small", "large"]) if h == 5 else "x"
        res[f"h{h}_breadth_x_move"] = _tab(f, ["breadth", "move"])
        if h == 5:
            res["h5_breadth_x_move_x_size"] = _tab(f, ["breadth", "move", "size"])
            res["h5_trend_x_move_x_breadth"] = _tab(f[f.trend != "unknown"], ["trend", "move", "breadth"])
            f["relq"] = pd.qcut(f["rel3"], 5, labels=False)
            res["h5_rel3_quintile_relfwd"] = _tab(f, ["relq"], "relfwd")
            res["h5_rel3_quintile_ex"] = _tab(f, ["relq"], "ex")
            res["h5_omean_quintile_ex"] = _tab(f.assign(oq=pd.qcut(f["omean"], 5, labels=False)), ["oq"])
            res["h5_regime_ex"] = _tab(f, ["trend", "agit"])
            res["corr_rel3_relfwd"] = float(f[["rel3", "relfwd"]].corr().iloc[0, 1])
            res["corr_omean_ex"] = float(f[["omean", "ex"]].corr().iloc[0, 1])
    return res

import numpy as np, pandas as pd
from scipy import stats

def clus_t(x, y, day):
    d = pd.DataFrame({"x": x, "y": y, "day": day}).dropna()
    if len(d) < 10: return np.nan, np.nan, len(d)
    X = np.column_stack([np.ones(len(d)), d["x"].values]); Y = d["y"].values
    XtX = np.linalg.inv(X.T @ X); b = XtX @ X.T @ Y; e = Y - X @ b
    G = d["day"].nunique(); meat = np.zeros((2, 2))
    for _, idx in d.groupby("day").indices.items():
        s = X[idx].T @ e[idx]; meat += np.outer(s, s)
    N = len(d); V = XtX @ meat @ XtX * G/(G-1)*(N-1)/(N-2)
    return b[1], b[1]/np.sqrt(V[1, 1]), N

def explore(data):
    bars = data["bars"]; rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            raw = df.get("debug_info.components.depth_below_high.last_history_value")
            depth_re = (c / c.rolling(30, min_periods=20).max() - 1) * 100
            depth = raw.astype(float).where(raw.notna(), depth_re)
            vol = c.pct_change().rolling(60, min_periods=20).std() * 100 * np.sqrt(30)
            hi = c.rolling(30, min_periods=20).apply(lambda a: len(a) - 1 - np.argmax(a), raw=True)
            ret30 = (c / c.shift(30) - 1) * 100
            for h in [5, 10]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                rows.append(pd.DataFrame({
                    "coin": coin, "window": w, "h": h,
                    "trend": df["regime_trend"].iloc[idx].values,
                    "agit": df["regime_agitation"].iloc[idx].values,
                    "depth": depth.iloc[idx].values,
                    "fc": df["forecast"].iloc[idx].astype(float).values,
                    "depthvol": (depth / vol).iloc[idx].values,
                    "dayssince": hi.iloc[idx].values,
                    "ret30": ret30.iloc[idx].values,
                    "fwd": fwd.iloc[idx].values,
                    "ts": df["timestamp"].iloc[idx].values}))
    g = pd.concat(rows).dropna(subset=["fwd"])
    g = g.join(g.groupby(["coin", "h"])["fwd"].mean().rename("mu"), on=["coin", "h"])
    g["ex"] = (g["fwd"] - g["mu"]) * 100
    g["day"] = pd.to_datetime(g["ts"]).dt.floor("D")
    cc = g[(g.trend == "choppy") & (g.agit == "calm")].dropna(subset=["depth"]).copy()
    cc["depth_wc"] = cc["depth"] - cc.groupby("coin")["depth"].transform("mean")
    out = {}
    res = []
    for h in [5, 10]:
        d = cc[cc.h == h]
        for v in ["depth", "fc", "depthvol", "depth_wc", "dayssince", "ret30"]:
            b, t, n = clus_t(d[v], d["ex"], d["day"])
            res.append({"h": h, "var": v, "slope": b, "t_clus": t, "n": n})
        m = d["ex"]; out[f"h{h} mean ex t"] = float(m.mean() / (m.std()/np.sqrt(len(m))))
    out["slopes (ex% on var)"] = pd.DataFrame(res)
    d5 = cc[cc.h == 5]
    out["h5 by window"] = d5.groupby("window").agg(n=("ex", "size"), ex=("ex", "mean"), depth=("depth", "mean"))
    out["h5 depth half x coin"] = d5.groupby(["coin", d5["depth"] < d5.groupby("coin")["depth"].transform("median")])["ex"].agg(["size", "mean"])
    out["h5 by depthvol tercile"] = d5.groupby(pd.qcut(d5["depthvol"], 3))["ex"].agg(["size", "mean", "std"])
    out["h5 by ret30 tercile"] = d5.groupby(pd.qcut(d5["ret30"], 3))["ex"].agg(["size", "mean", "std"])
    out["h10 by depth tercile"] = cc[cc.h == 10].groupby(pd.qcut(cc[cc.h == 10]["depth"], 3))["ex"].agg(["size", "mean", "std"])
    return out

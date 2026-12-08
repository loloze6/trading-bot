def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            hi = c.rolling(30, min_periods=20).max()
            depth = c / hi - 1
            z = (depth - depth.rolling(60, min_periods=20).mean()) / depth.rolling(60, min_periods=20).std()
            fc = b["forecast"].astype(float)
            ts = pd.to_datetime(b["timestamp"])
            for h in (7, 10, 14):
                fwd = c.shift(-h) / c - 1
                for off in range(0, h, max(1, h // 3)):
                    idx = np.arange(off, len(b), h)
                    rows.append(pd.DataFrame({
                        "coin": coin, "win": w, "h": h, "off": off,
                        "depth": depth.iloc[idx].values, "z": z.iloc[idx].values,
                        "fc": fc.iloc[idx].values, "fwd": fwd.iloc[idx].values,
                        "trend": b["regime_trend"].iloc[idx].values,
                        "agit": b["regime_agitation"].iloc[idx].values,
                        "day": ts.iloc[idx].dt.floor("D").values}))
    df = pd.concat(rows).dropna(subset=["fwd", "depth"])
    base = df[df.off == 0]
    drift = base.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    out = {}

    def summ(d):
        g = d.groupby("day")["ex"].sum()
        t = g.mean() / (g.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan
        return pd.Series({"n": len(d), "days": len(g), "mean_ex": d["ex"].mean(), "mean_fwd": d["fwd"].mean(), "t": t})

    def slope(d, col):
        # regression of ex on col, t clustered by day (sum scores per day)
        x = d[col].values; y = d["ex"].values
        x = x - x.mean()
        b1 = (x * y).sum() / (x * x).sum()
        e = y - y.mean() - b1 * x
        sc = pd.Series(x * e).groupby(d["day"].values).sum()
        se = np.sqrt((sc ** 2).sum()) / (x * x).sum()
        return pd.Series({"n": len(d), "days": d["day"].nunique(), "slope": b1, "t": b1 / se})

    r = []
    for h in (7, 10, 14):
        for off in sorted(df[df.h == h].off.unique()):
            for tr in ("choppy", "falling", "rising"):
                d = df[(df.h == h) & (df.off == off) & (df.trend == tr)].dropna(subset=["z"])
                for col in ("depth", "z"):
                    s = slope(d, col); s["h"] = h; s["off"] = off; s["trend"] = tr; s["x"] = col
                    r.append(s)
    out["slope_ex_on_depth_or_z"] = pd.DataFrame(r).set_index(["h", "off", "trend", "x"]).round(4)

    d = df[(df.h == 10) & (df.trend == "choppy")].copy()
    d["dq"] = pd.qcut(d["depth"].rank(method="first"), 4, labels=["deep", "q2", "q3", "near"])
    r = []
    for key, x in d.groupby(["dq", "agit"], observed=True):
        s = summ(x); s["key"] = str(key); r.append(s)
    out["choppy10_alloffsets_depthquart_by_agit"] = pd.DataFrame(r).set_index("key").round(4)
    out["corr_depth_z_choppy"] = float(d[["depth", "z"]].dropna().corr().iloc[0, 1])
    d2 = d.dropna(subset=["z"]).copy()
    d2["zq"] = pd.qcut(d2["z"].rank(method="first"), 4, labels=["zdeep", "zq2", "zq3", "znear"])
    r = []
    for key, x in d2.groupby(["dq", "zq"], observed=True):
        s = summ(x); s["key"] = str(key); r.append(s)
    out["choppy10_depth_x_z"] = pd.DataFrame(r).set_index("key").round(4)
    r = []
    for key, x in d.groupby(["dq", "win"], observed=True):
        pass
    d["wgrp"] = np.where(d["win"].str[1:].astype(int) <= 9, "w1-9", "w10-18")
    for key, x in d.groupby(["dq", "wgrp"], observed=True):
        s = summ(x); s["key"] = str(key); r.append(s)
    out["choppy10_depthquart_by_halfwindows"] = pd.DataFrame(r).set_index("key").round(4)
    return out

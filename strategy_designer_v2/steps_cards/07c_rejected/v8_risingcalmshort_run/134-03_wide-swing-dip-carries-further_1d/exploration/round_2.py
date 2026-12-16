import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sw20 = r1.abs().rolling(20).mean()
            swz = (sw20 - sw20.rolling(60, min_periods=20).mean()) / sw20.rolling(60, min_periods=20).std()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            feats = {}
            for L in [3, 5, 10]:
                fL = c / c.shift(L) - 1
                feats[f"f{L}"] = fL
                feats[f"f{L}z"] = (fL - fL.rolling(60, min_periods=20).mean()) / fL.rolling(60, min_periods=20).std()
                feats[f"f{L}n"] = fL / (sw20 * np.sqrt(L))
            for h in [7, 10, 14]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "win": w, "h": h,
                                  "ts": b["timestamp"].values[idx], "fwd": fwd.values[idx],
                                  "swz": swz.values[idx], "rc": rc.values[idx]})
                for k, v in feats.items():
                    d[k] = v.values[idx]
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["fwd"])
    df["mu"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["mu"]
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    r = df[df.rc].copy()

    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        n = len(g)
        if n < 8:
            return pd.Series({"n": n})
        xv = g[x] - g[x].mean()
        b = (xv * g["ex"]).sum() / (xv ** 2).sum()
        res = g["ex"] - g["ex"].mean() - b * xv
        s = (xv * res).groupby(g["ts"]).sum()
        se = np.sqrt((s ** 2).sum()) / (xv ** 2).sum()
        return pd.Series({"n": n, "days": g["ts"].nunique(), "slope": b, "t": b / se,
                          "corr": np.corrcoef(g[x], g["ex"])[0, 1]})

    out = {}
    tab = []
    for h in [7, 10, 14]:
        for x in ["f3", "f3z", "f3n", "f5z", "f5n", "f10z", "f10n", "swz"]:
            s = slope(r[r.h == h], x); s["h"] = h; s["x"] = x; tab.append(s)
    out["slopes_rc_all"] = pd.DataFrame(tab).set_index(["h", "x"])
    tab = []
    for h in [7, 10, 14]:
        for x in ["f3z", "f5z", "f10z", "swz"]:
            s = slope(r[(r.h == h) & (r["f3"] < 0)], x); s["h"] = h; s["x"] = x; tab.append(s)
    out["slopes_rc_fell3"] = pd.DataFrame(tab).set_index(["h", "x"])
    tab = []
    for h in [7, 14]:
        for x in ["f3z", "f5z", "swz"]:
            s = slope(df[(df.h == h) & ~df.rc], x); s["h"] = h; s["x"] = x; tab.append(s)
    out["slopes_not_rc"] = pd.DataFrame(tab).set_index(["h", "x"])
    r10 = r[r.h == 10].copy()
    r10["f5z_t"] = pd.qcut(r10["f5z"], 3, labels=["lo", "mid", "hi"])
    out["h10_f5z_tercile"] = r10.groupby("f5z_t")["ex"].agg(["count", "mean"])
    r7 = r[r.h == 7].copy()
    r7["neg"] = r7["f5z"] < 0
    out["h7_f5z_by_year"] = r7.groupby("year").apply(lambda g: slope(g, "f5z"))
    out["h7_f5z_by_coin"] = r7.groupby("coin").apply(lambda g: slope(g, "f5z"))
    return out

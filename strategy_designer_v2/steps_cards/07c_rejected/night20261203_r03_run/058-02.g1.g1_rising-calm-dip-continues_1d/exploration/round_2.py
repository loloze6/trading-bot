import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    coin_mean = {}
    for coin, wins in bars.items():
        for h in (2, 5, 10):
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            coin_mean[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; hgh = df["high"]; lo = df["low"]; op = df["open"]
            ret = c.pct_change()
            vol30 = ret.rolling(30, min_periods=20).std()
            d5 = (c / c.rolling(5, min_periods=1).max() - 1) / vol30
            d10 = (c / c.rolling(10, min_periods=1).max() - 1) / vol30
            d20 = (c / c.rolling(20, min_periods=1).max() - 1) / vol30
            r1 = ret / vol30
            ext20 = (c / c.rolling(20, min_periods=10).mean() - 1) / vol30
            upsh = (hgh - np.maximum(c, op)) / (hgh - lo).replace(0, np.nan)
            vr = df["volume"] / df["volume"].rolling(20, min_periods=10).mean()
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            n = len(df)
            for i in range(n):
                if not rc.iloc[i]:
                    continue
                d = {"coin": coin, "pos": i, "ts": str(df["timestamp"].iloc[i])[:10],
                     "d5": d5.iloc[i], "d10": d10.iloc[i], "d20": d20.iloc[i], "r1": r1.iloc[i],
                     "ext20": ext20.iloc[i], "upsh": upsh.iloc[i], "vr": vr.iloc[i]}
                for h in (2, 5, 10):
                    d[f"x{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - coin_mean[(coin, h)]) if i + h < n else np.nan
                    d[f"g{h}"] = (i % h == 0)
                rows.append(d)
    R = pd.DataFrame(rows)

    def daytstat(sub, col):
        s = sub.groupby("ts")[col].sum()
        m = sub[col].mean()
        if len(s) < 3 or s.std() == 0:
            return m, np.nan, len(s)
        se = s.std(ddof=1) / np.sqrt(len(s)) * len(s) / len(sub)
        return m, m / se, len(s)

    out = {}
    # all-bars bucket means (overlapping, information) plus grid t on 5 offsets for 5-bar
    tab = []
    for var in ("d5", "d10", "d20", "r1", "ext20", "upsh", "vr"):
        for h in (2, 5, 10):
            s = R.dropna(subset=[var, f"x{h}"]).copy()
            s["q"] = pd.qcut(s[var], 4, labels=False, duplicates="drop")
            for q, g in s.groupby("q"):
                gg = g[g[f"g{h}"]]
                m, t, nd = daytstat(gg, f"x{h}")
                tab.append({"var": var, "h": h, "q": q, "var_mean": round(g[var].mean(), 2),
                            "allbars_x%": round(100 * g[f"x{h}"].mean(), 2),
                            "grid_x%": round(100 * m, 2), "grid_t": round(t, 2) if t == t else t, "days": nd})
    T = pd.DataFrame(tab)
    out["d5 d10 d20 quartiles"] = T[T["var"].isin(["d5", "d10", "d20"])].reset_index(drop=True)
    out["r1 ext20 quartiles"] = T[T["var"].isin(["r1", "ext20"])].reset_index(drop=True)
    out["upsh vr quartiles"] = T[T["var"].isin(["upsh", "vr"])].reset_index(drop=True)
    # deepest d5 quartile, 5-bar, each grid offset separately
    s = R.dropna(subset=["d5", "x5"]).copy()
    thr = s["d5"].quantile(0.25)
    off = []
    for o in range(5):
        g = s[(s["pos"] % 5 == o) & (s["d5"] <= thr)]
        m, t, nd = daytstat(g, "x5")
        off.append({"offset": o, "x5%": 100 * m, "t": t, "days": nd})
    out["deepest d5 quartile x5 by grid offset"] = pd.DataFrame(off)
    by = []
    for k, g in s[s["d5"] <= thr].groupby("coin"):
        by.append({"coin": k, "allbars_x5%": 100 * g["x5"].mean(), "n": len(g)})
    out["deepest d5 quartile by coin (all bars)"] = pd.DataFrame(by)
    return out

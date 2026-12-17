def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [12, 24, 48, 96, 168]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r24 = c / c.shift(24) - 1
            z = r24 / r24.abs().rolling(720, min_periods=200).mean()
            vr = v.rolling(24).mean() / v.shift(24).rolling(720, min_periods=200).mean()
            n = len(b)
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, n, h)
                d = pd.DataFrame({"coin": coin, "win": w, "h": h, "z": z.values[idx], "vr": vr.values[idx],
                                  "fwd": fwd.values[idx], "fc": b["forecast"].values[idx],
                                  "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx],
                                  "day": pd.to_datetime(b["timestamp"].values[idx]).floor("D"),
                                  "year": pd.to_datetime(b["timestamp"].values[idx]).year})
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["un"] = df["fwd"] - df["drift"]
    df = df.dropna(subset=["z", "vr"])
    df["prod"] = -df["z"] * df["vr"]

    def tday(g):
        s = g.groupby("day")["un"].sum()
        nd = len(s)
        if nd < 5: return np.nan
        m = g["un"].sum() / nd
        return m / (s.std(ddof=1) / np.sqrt(nd))

    def summ(g):
        return pd.Series({"n": len(g), "mean_un%": 100 * g["un"].mean(), "t_day": tday(g),
                          "mean_tot%": 100 * g["fwd"].mean()})

    out = {}
    falls = df[df["prod"] > 0].copy()
    falls["q"] = falls.groupby("h")["prod"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["falls by prod quintile x h"] = falls.groupby(["h", "q"]).apply(summ)
    rises = df[df["prod"] < 0].copy()
    rises["q"] = rises.groupby("h")["prod"].transform(lambda x: pd.qcut(-x, 5, labels=False, duplicates="drop"))
    out["rises by -prod quintile x h"] = rises[rises.h.isin([24, 48, 96])].groupby(["h", "q"]).apply(summ)
    f48 = falls[falls.h == 48].copy()
    f48["zq"] = pd.qcut(-f48["z"], 3, labels=["small", "mid", "large"])
    f48["vq"] = pd.qcut(f48["vr"], 3, labels=["light", "mid", "heavy"])
    out["falls48 by size x vol"] = f48.groupby(["zq", "vq"]).apply(summ)
    top = falls[falls.q == 4]
    out["top fifth falls by regime x h"] = top[top.h.isin([24, 48, 96])].groupby(["h", "trend", "agit"]).apply(summ)
    out["top fifth falls48 by coin"] = top[top.h == 48].groupby("coin").apply(summ)
    out["top fifth falls48 by year"] = top[top.h == 48].groupby("year").apply(summ)
    return out

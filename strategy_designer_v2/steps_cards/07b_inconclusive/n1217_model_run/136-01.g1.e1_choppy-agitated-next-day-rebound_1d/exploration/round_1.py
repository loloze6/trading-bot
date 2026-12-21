def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sw = r1.rolling(60, min_periods=20).std().shift(1)
            n = len(b)
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                grid = np.zeros(n, dtype=bool); grid[::h] = True
                df = pd.DataFrame({"coin": coin, "win": w, "h": h, "pos": np.arange(n),
                                   "r1": r1, "z": -r1 / sw, "fwd": fwd, "grid": grid,
                                   "trend": b["regime_trend"], "agit": b["regime_agitation"],
                                   "year": pd.to_datetime(b["timestamp"]).dt.year,
                                   "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
                rows.append(df)
    A = pd.concat(rows)
    A = A[A["grid"] & A["fwd"].notna()]
    drift = A.groupby(["coin", "h"])["fwd"].transform("mean")
    A["ex"] = A["fwd"] - drift
    A["reg"] = A["trend"].astype(str) + " " + A["agit"].astype(str)
    falls = A[(A["r1"] < 0) & A["z"].notna()].copy()

    def tday(d):
        s = d.groupby("day")["ex"].sum()
        if len(s) < 3: return np.nan
        return s.mean() / (s.std(ddof=1) / np.sqrt(len(s)))

    out = {}
    # by regime and horizon
    g = []
    for (reg, h), d in falls.groupby(["reg", "h"]):
        g.append({"reg": reg, "h": h, "n": len(d), "mean_ex%": d["ex"].mean()*100, "t_day": tday(d),
                  "corr_z_ex": d[["z", "ex"]].corr().iloc[0, 1]})
    out["falls by regime x horizon"] = pd.DataFrame(g)
    # choppy agitated, by z quintile, h=1 and 2
    ca = falls[falls["reg"] == "choppy agitated"]
    ch = falls[falls["trend"] == "choppy"]
    q = []
    for nm, d0 in (("choppy agitated", ca), ("choppy all", ch)):
        for h in (1, 2, 3):
            d = d0[d0["h"] == h].copy()
            d["q"] = pd.qcut(d["z"], 4, labels=False, duplicates="drop")
            for qq, dd in d.groupby("q"):
                q.append({"set": nm, "h": h, "q": qq, "n": len(dd), "z_mean": dd["z"].mean(),
                          "mean_ex%": dd["ex"].mean()*100, "t_day": tday(dd)})
    out["by fall-z quartile"] = pd.DataFrame(q)
    # choppy agitated h=1: by coin, by year
    d1 = ca[ca["h"] == 1]
    out["CA h1 by coin"] = d1.groupby("coin")["ex"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"]*100)
    out["CA h1 by year"] = d1.groupby("year")["ex"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"]*100)
    d2 = ca[ca["h"] == 2]
    out["CA h2 by year"] = d2.groupby("year")["ex"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"]*100)
    # weighted by z (like main measure) per horizon, choppy agitated & choppy
    wz = []
    for nm, d0 in (("choppy agitated", ca), ("choppy all", ch), ("all", falls)):
        for h in (1, 2, 3, 5):
            d = d0[d0["h"] == h]
            s = (d["z"].clip(upper=4) * d["ex"]).groupby(d["day"]).sum()
            wz.append({"set": nm, "h": h, "n": len(d), "days": len(s),
                       "t_weighted": s.mean() / (s.std(ddof=1)/np.sqrt(len(s)))})
    out["z-weighted t"] = pd.DataFrame(wz)
    return out

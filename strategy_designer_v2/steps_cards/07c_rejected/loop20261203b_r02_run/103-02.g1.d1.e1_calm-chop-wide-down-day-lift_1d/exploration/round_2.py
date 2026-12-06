def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            hl = (b["high"] - b["low"])
            ratio = hl / hl.rolling(20).mean() - 1
            body = b["close"] / b["open"] - 1
            year = pd.to_datetime(b["timestamp"]).dt.year
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            cc = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            r5 = b["close"] / b["close"].shift(5) - 1
            for h in (1, 2, 3, 5, 7, 10):
                fwd = b["close"].shift(-h) / b["close"] - 1
                grid = (np.arange(len(b)) % h) == 0
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "ratio": ratio, "body": body, "r5": r5,
                                  "fwd": fwd, "cc": cc, "grid": grid, "year": year, "day": day,
                                  "fc": b["forecast"]})
                rows.append(d[grid & d["fwd"].notna()])
    df = pd.concat(rows, ignore_index=True)
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    sd = df.groupby(["coin", "h"])["fwd"].std().rename("usd")
    df = df.join(drift, on=["coin", "h"]).join(sd, on=["coin", "h"])
    df["unu"] = df["fwd"] - df["drift"]
    df["str"] = df["unu"] / df["usd"]
    c = df[df["cc"] & df["ratio"].notna()].copy()
    out = {}
    def clslope(g, x):
        g = g.dropna(subset=[x, "unu"])
        X = g[x] - g[x].mean()
        b_ = (X * (g["unu"] - g["unu"].mean())).sum() / (X ** 2).sum()
        e = g["unu"] - g["unu"].mean() - b_ * X
        s = (X * e).groupby(g["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
        return b_, b_ / se, len(g), G
    sl = {}
    for h in (1, 2, 3, 5, 7, 10):
        g = c[c.h == h]
        for v in ("ratio", "body", "r5"):
            sl[f"h{h}_{v}"] = clslope(g, v)
    out["clustered_slopes(slope,t,n,days)"] = pd.DataFrame(sl, index=["slope", "t", "n", "days"]).T
    # halves of width: above vs below coin's 20d mean, per h
    c["wide"] = np.where(c["ratio"] > 0, "wide", "narrow")
    def agg(g):
        x = g["unu"]; n = len(x)
        s = x.groupby(g["day"]).sum(); G = len(s)
        t = x.mean() / (np.sqrt(((s - s.mean()*0) ** 2).sum()) / n) if n > 2 else np.nan
        return pd.Series({"n": n, "mean_unu_%": 100 * x.mean(), "t_simple": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan,
                          "strength": g["str"].mean(), "mean_tot_%": 100 * g["fwd"].mean()})
    out["wide_vs_narrow_by_h"] = c.groupby(["h", "wide"]).apply(agg)
    c2 = c[c.h == 2].copy()
    c2["wq"] = pd.qcut(c2["ratio"], 4, labels=["q1", "q2", "q3", "q4"])
    out["h2_wq"] = c2.groupby("wq").apply(agg)
    out["h2_wq_year"] = c2.groupby(["year", "wq"]).apply(agg)
    out["h2_wq_coin_wide"] = c2.groupby(["coin", "wide"]).apply(agg)
    c1 = c[c.h == 1].copy()
    out["h1_wide_year"] = c1.groupby(["year", "wide"]).apply(agg)
    # tested cases: forecast>0
    f = c[(c.h == 5)]
    f["pos"] = np.where(f["fc"] > 0, "fc>0", "fc=0")
    out["h5_by_forecast_on"] = f.groupby("pos").apply(agg)
    return out

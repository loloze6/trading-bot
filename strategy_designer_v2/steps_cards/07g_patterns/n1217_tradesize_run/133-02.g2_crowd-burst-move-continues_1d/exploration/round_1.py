def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            tc = b["trade_count"].astype(float)
            vol = b["volume"].astype(float)
            ats = vol / tc.replace(0, np.nan)
            b["tcr"] = tc / tc.shift(1).rolling(30, min_periods=20).mean() - 1
            ats3 = vol.rolling(3).sum() / tc.rolling(3).sum()
            b["atsr"] = ats3 / ats.shift(3).rolling(30, min_periods=20).mean() - 1
            b["mv3"] = c / c.shift(3) - 1
            b["r1"] = c / c.shift(1) - 1
            b["vol20"] = b["r1"].rolling(20, min_periods=10).std()
            b["fwd"] = c.shift(-H) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin","win","pos","day","forecast","tcr","atsr","mv3","r1","vol20","fwd",
                           "regime_trend","regime_agitation","postRebalance_current_allocation"]])
    df = pd.concat(rows, ignore_index=True)
    drift = df[df.pos % H == 0].groupby("coin")["fwd"].mean()
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    g = df[(df.pos % H == 0) & df.fwd.notna()].copy()
    g["sgn"] = np.sign(g["mv3"])
    g["sx"] = g["ex"] * g["sgn"]
    def summ(x):
        x = x.dropna()
        if len(x) < 3: return pd.Series({"n": len(x), "mean": np.nan, "t": np.nan})
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x)))})
    out = {}
    cases = g[g.forecast != 0]
    out["cases by side (signed excess)"] = cases.groupby(np.sign(cases.forecast))["sx"].apply(summ).unstack()
    out["cases by regime"] = cases.groupby(["regime_trend","regime_agitation"])["sx"].apply(summ).unstack()
    # all grid bars: signed excess by tcr quintile, split by ats below/above
    g2 = g.dropna(subset=["tcr","atsr","mv3"]).copy()
    g2["tcq"] = pd.qcut(g2.tcr, 5, labels=False)
    g2["small"] = (g2.atsr < 0).map({True: "ats_below", False: "ats_above"})
    out["all bars: signed excess by tcr quintile x ats"] = g2.groupby(["tcq","small"])["sx"].apply(summ).unstack()
    g2["atq"] = pd.qcut(g2.atsr, 5, labels=False)
    out["all bars: signed excess by ats quintile"] = g2.groupby("atq")["sx"].apply(summ).unstack()
    g2["mvq"] = pd.qcut(g2.mv3, 5, labels=False)
    out["all bars: raw excess by mv3 quintile"] = g2.groupby("mvq")["ex"].apply(summ).unstack()
    out["all bars: raw excess by mv3 quintile, tcr top quintile"] = g2[g2.tcq == 4].groupby("mvq")["ex"].apply(summ).unstack()
    out["all bars: raw excess by mv3 quintile, tcr bottom 2"] = g2[g2.tcq <= 1].groupby("mvq")["ex"].apply(summ).unstack()
    g2["vq"] = g2.groupby("coin")["vol20"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["signed excess, tcr top quintile, by vol tercile"] = g2[g2.tcq == 4].groupby("vq")["sx"].apply(summ).unstack()
    out["raw excess by regime (all grid)"] = g2.groupby(["regime_trend","regime_agitation"])["ex"].apply(summ).unstack()
    out["signed excess tcr top quintile by regime"] = g2[g2.tcq == 4].groupby(["regime_trend","regime_agitation"])["sx"].apply(summ).unstack()
    # book daily
    dd = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; dd.append(d)
    dd = pd.concat(dd, ignore_index=True)
    dd["wd"] = pd.to_datetime(dd["day"]).dt.dayofweek
    out["book daily by weekday"] = dd.groupby("wd")["book_return"].apply(summ).unstack()
    out["book daily by window"] = dd.groupby("win")["book_return"].apply(summ).unstack()
    return out

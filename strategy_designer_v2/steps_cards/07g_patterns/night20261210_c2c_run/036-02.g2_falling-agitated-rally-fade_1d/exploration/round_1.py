def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # drift: mean 3-bar return over all windows on grid
        allr = []
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            b["fwd3"] = c.shift(-3) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            rng = (h - l) / c
            mr = rng.rolling(30).mean()
            b["s3"] = (c / c.shift(3) - 1) / mr
            b["s1"] = (c / c.shift(1) - 1) / mr
            b["s10"] = (c / c.shift(10) - 1) / mr
            b["s20"] = (c / c.shift(20) - 1) / mr
            b["cloc"] = (c - l) / (h - l).replace(0, np.nan)
            b["wide"] = rng / mr
            b["volr"] = b["volume"] / b["volume"].rolling(30).mean()
            b["dhi20"] = (c / c.rolling(20).max() - 1) / mr
            b["dlo20"] = (c / c.rolling(20).min() - 1) / mr
            b["vol10_30"] = rng.rolling(10).mean() / mr
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            g = b.iloc[::3].copy()
            allr.append(g["fwd3"].dropna())
            g["coin"] = coin; g["win"] = w
            frames.append(g)
        drift = pd.concat(allr).mean()
        sd = pd.concat(allr).std()
        for g in frames:
            g["u"] = -(g["fwd3"] - drift)  # short gain unusual
            g["str"] = g["u"] / sd
            rows.append(g)
    D = pd.concat(rows)
    D = D[(D.regime_trend == "falling") & (D.regime_agitation == "agitated")].dropna(subset=["u"])
    out = {"n_fa_cases": len(D), "mean_short_unusual": D["u"].mean(),
           "t": D["u"].mean() / (D["u"].std() / np.sqrt(len(D)))}
    def binq(col, q=5):
        x = D.dropna(subset=[col]).copy()
        x["bin"] = pd.qcut(x[col], q, duplicates="drop")
        r = x.groupby("bin", observed=True)["u"].agg(["count", "mean", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        r["rho_all"] = stats.spearmanr(x[col], x["u"]).correlation
        return r.drop(columns="std")
    for col in ["s3", "s1", "s10", "s20", "cloc", "wide", "volr", "dhi20", "dlo20", "vol10_30"]:
        out["bin_" + col] = binq(col)
    for k in ["wd", "yr", "coin", "win"]:
        r = D.groupby(k)["u"].agg(["count", "mean", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        out["by_" + k] = r.drop(columns="std")
    return out

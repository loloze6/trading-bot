import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H = 5
    rows = []
    allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); o = b["open"].astype(float)
            hi = b["high"].astype(float); lo = b["low"].astype(float)
            rng = (hi - lo) / c.shift(1)
            b["width"] = rng / rng.rolling(20).mean()
            b["ret1"] = c / c.shift(1) - 1
            b["ret5"] = c / c.shift(5) - 1
            b["ret20"] = c / c.shift(20) - 1
            b["ret60"] = c / c.shift(60) - 1
            b["clv"] = (c - lo) / (hi - lo)
            b["vol20"] = b["ret1"].rolling(20).std()
            b["vol60"] = b["ret1"].rolling(60).std()
            b["volratio"] = b["vol20"] / b["vol60"]
            b["dist_hi20"] = c / hi.rolling(20).max() - 1
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd10"] = c.shift(-10) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            b["wd"] = ts.dt.dayofweek
            b["year"] = ts.dt.year
            b["coin"] = coin; b["win"] = w
            g = b.iloc[::H]
            g = g[g["fwd"].notna()]
            allret.append(g[["coin", "fwd"]])
            ra = g[(g["regime_trend"] == "rising") & (g["regime_agitation"] == "agitated")]
            rows.append(ra)
    allr = pd.concat(allret)
    drift = allr.groupby("coin")["fwd"].mean()
    d = pd.concat(rows)
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    out = {}
    out["n_ra_cases"] = len(d)
    out["drift_5d_by_coin"] = drift
    out["ra_mean_ex"] = pd.Series({"mean": d["ex"].mean(), "t": stats.ttest_1samp(d["ex"], 0).statistic,
                                   "mean_fwd": d["fwd"].mean()})
    def q(col, k=4):
        x = d[[col, "ex"]].dropna()
        x["bin"] = pd.qcut(x[col], k, labels=False, duplicates="drop")
        r = x.groupby("bin").agg(lo=(col, "min"), hi=(col, "max"), mean_ex=("ex", "mean"),
                                 n=("ex", "size"), sd=("ex", "std"))
        r["t"] = r["mean_ex"] / (r["sd"] / np.sqrt(r["n"]))
        rho = stats.spearmanr(x[col], x["ex"])
        r.loc["spearman", "mean_ex"] = rho.correlation; r.loc["spearman", "t"] = rho.pvalue
        return r.drop(columns="sd")
    for col in ["width", "ret1", "ret5", "ret20", "ret60", "clv", "vol20", "volratio", "dist_hi20"]:
        out["q_" + col] = q(col)
    for col in ["wd", "year", "coin", "win"]:
        r = d.groupby(col)["ex"].agg(["mean", "count", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        out["by_" + col] = r.drop(columns="std")
    return out

import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            if len(c) > 1:
                allr.append(c[1:] / c[:-1] - 1)
        mu = float(np.nanmean(np.concatenate(allr))) if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            h = b["high"].astype(float).values
            l = b["low"].astype(float).values
            n = len(c)
            def fwd(k):
                r = np.full(n, np.nan)
                if n > k:
                    r[:-k] = c[k:] / c[:-k] - 1
                return r
            rng = h - l
            cl = np.where(rng > 0, 2 * (c - l) / np.where(rng > 0, rng, 1) - 1, np.nan)
            chg = np.full(n, np.nan); chg[1:] = c[1:] / c[:-1] - 1
            ts = pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({
                "coin": coin, "win": w, "year": ts.dt.year.values,
                "cl": cl, "r1": fwd(1) - mu, "r2": fwd(2) - 2 * mu, "r3": fwd(3) - 3 * mu,
                "chg": chg, "rngpct": rng / c,
                "day": ts.dt.floor("D").values,
                "reg": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "p2": (np.arange(n) % 2 == 0), "p3": (np.arange(n) % 3 == 0)}))
    d = pd.concat(rows, ignore_index=True)
    d = d[d["cl"].notna()]

    def agg(x):
        x = x.dropna()
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": len(x), "mean%": x.mean() * 100, "t": x.mean() / (x.std() / np.sqrt(len(x)))})

    def tab(df, keys, col="r1"):
        return df.groupby(keys)[col].apply(agg).unstack()

    out = {}
    rg = d[d["reg"]].copy()
    rg["q"] = pd.qcut(rg["cl"], 5, labels=False)
    out["CA: close-loc quintile, next 1d excess"] = tab(rg, "q")
    out["CA: quintile, next 2d nonovl"] = tab(rg[rg.p2], "q", "r2")
    out["CA: quintile, next 3d nonovl"] = tab(rg[rg.p3], "q", "r3")
    rg["upper"] = rg["cl"] > 0
    out["CA: coin x upper, next 1d"] = tab(rg, ["coin", "upper"])
    out["CA: year x upper, next 1d"] = tab(rg, ["year", "upper"])
    u = rg[rg.upper & rg.r1.notna()]
    s = stats.linregress(u["cl"], u["r1"])
    out["CA upper half: slope r1 on cl"] = f"slope {s.slope:.5f} t {s.slope/s.stderr:.2f} n {len(u)}"
    lo = rg[(~rg.upper) & rg.r1.notna()]
    s2 = stats.linregress(lo["cl"], lo["r1"])
    out["CA lower half: slope r1 on cl"] = f"slope {s2.slope:.5f} t {s2.slope/s2.stderr:.2f} n {len(lo)}"
    rg["upday"] = rg["chg"] > 0
    out["CA upper: by up/down day, next 1d"] = tab(rg[rg.upper], "upday")
    med = rg.groupby("coin")["rngpct"].transform("median")
    rg["wide"] = rg["rngpct"] > med
    out["CA upper: by wide range, next 1d"] = tab(rg[rg.upper], "wide")
    out["CA upper: wide x upday, next 1d"] = tab(rg[rg.upper], ["wide", "upday"])
    # graded within upper half on wide days
    uw = rg[rg.upper & rg.wide & rg.r1.notna()]
    s3 = stats.linregress(uw["cl"], uw["r1"])
    out["CA upper wide: slope r1 on cl"] = f"slope {s3.slope:.5f} t {s3.slope/s3.stderr:.2f} n {len(uw)}"
    # top quintile across all regimes
    top = d[d["cl"] > 0.6].copy()
    top["rg"] = top["trend"].astype(str) + "-" + top["agit"].astype(str)
    out["all regimes: top-fifth close, next 1d by regime"] = tab(top, "rg")
    out["CA: n distinct days"] = int(rg["day"].nunique())
    return out

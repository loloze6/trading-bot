import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            m1 = v.rolling(30).mean(); m0 = v.shift(30).rolling(30).mean()
            b["vg"] = np.log(m1 / m0)
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            # age of rising agitated run within window
            grp = (ra != ra.shift()).cumsum()
            b["age"] = ra.groupby(grp).cumcount() + 1
            b["ra"] = ra
            b["ret5d"] = c / c.shift(5) - 1
            b["ret20d"] = c / c.shift(20) - 1
            for h in (3, 5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin","win","pos","year","day","close","vg","ra","age","ret5d","ret20d","f3","f5","f10","f20"]])
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # coin drift per horizon over all windows (grid)
    res = []
    for h in (3, 5, 10, 20):
        g = d[d["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["u"] = g[f"f{h}"] - g["coin"].map(drift)
        s = g[g["ra"]].dropna(subset=["u", "vg"])
        q = pd.qcut(s["vg"], 3, labels=["shrunk", "mid", "grown"])
        for lab in ["shrunk", "mid", "grown"]:
            x = s.loc[q == lab, "u"]
            res.append({"h": h, "vg_tercile": lab, "n": len(x), "mean_unusual%": 100*x.mean(), "t": x.mean()/(x.std()/np.sqrt(len(x)))})
        r, p = stats.spearmanr(s["vg"], s["u"])
        res.append({"h": h, "vg_tercile": "spearman", "n": len(s), "mean_unusual%": r, "t": np.nan})
        # all RA mean total and unusual
        res.append({"h": h, "vg_tercile": "all_RA_total", "n": len(s), "mean_unusual%": 100*s[f"f{h}"].mean(),
                    "t": s[f"f{h}"].mean()/(s[f"f{h}"].std()/np.sqrt(len(s)))})
    out["RA by volume growth tercile, horizons"] = pd.DataFrame(res)
    # h=10: early vs late phase
    h = 10
    g = d[d["pos"] % h == 0].copy()
    drift = g.groupby("coin")["f10"].mean()
    g["u"] = g["f10"] - g["coin"].map(drift)
    s = g[g["ra"]].dropna(subset=["u", "vg"]).copy()
    s["phase"] = np.where(s["age"] <= 42, "early", "late")
    s["vgs"] = np.where(s["vg"] > 0, "grown", "shrunk")
    out["h10 phase x vg sign"] = s.groupby(["phase", "vgs"])["u"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    out["h10 corr vg-u by coin"] = s.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "spearman": stats.spearmanr(x["vg"], x["u"])[0], "mean_u%": 100*x["u"].mean()}))
    out["h10 corr vg-u by year"] = s.groupby("year").apply(lambda x: pd.Series({"n": len(x), "spearman": stats.spearmanr(x["vg"], x["u"])[0] if len(x) > 3 else np.nan, "mean_u%": 100*x["u"].mean()}))
    # other situations in RA for short side: past 20d return (overextension), age
    s["r20q"] = pd.qcut(s["ret20d"], 3, labels=["low", "mid", "high"])
    out["h10 RA by 20d return tercile"] = s.groupby("r20q")["u"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    s["ageq"] = pd.cut(s["age"], [0, 42, 100, 200, 10000])
    out["h10 RA by age"] = s.groupby("ageq")["u"].agg(["count", "mean"])
    out["h10 RA vg x r20 spearman"] = stats.spearmanr(s["vg"], s["ret20d"], nan_policy="omit")[0]
    return out

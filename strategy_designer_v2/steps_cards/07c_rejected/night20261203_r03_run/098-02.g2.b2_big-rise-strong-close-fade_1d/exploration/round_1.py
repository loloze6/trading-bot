import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df.reset_index(drop=True).copy()
            c = d["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            d["rise_sd"] = r1 / sd20.shift(1)
            rng = (d["high"] - d["low"]).astype(float)
            d["cloc"] = np.where(rng > 0, (c - d["low"]) / rng, np.nan)
            d["r5"] = c.pct_change(5) / (sd20 * np.sqrt(5))
            d["rc"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            for h in (1, 2, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(len(d)) % h) == 0
                for i in np.where(grid & fwd.notna().values)[0]:
                    rows.append(dict(coin=coin, w=w, h=h, i=i, fwd=fwd.iloc[i],
                                     rc=d["rc"].iloc[i], rise=d["rise_sd"].iloc[i],
                                     cloc=d["cloc"].iloc[i], r5=d["r5"].iloc[i],
                                     ts=str(d["timestamp"].iloc[i])[:10],
                                     yr=str(d["timestamp"].iloc[i])[:4]))
    X = pd.DataFrame(rows)
    X["drift"] = X.groupby(["coin", "h"])["fwd"].transform("mean")
    X["ex"] = X["fwd"] - X["drift"]
    out = {}
    R = X[X.rc].dropna(subset=["rise", "cloc"])
    out["rc counts by h"] = R.groupby("h").size()
    # strong-close big-rise cases, short-signed excess
    def tt(s, by):
        g = pd.DataFrame({"v": s, "by": by}).groupby("by")["v"].sum()
        n = len(g)
        return pd.Series({"mean": s.mean(), "t_dayclust": g.mean() / (g.std() / np.sqrt(n)) if n > 2 else np.nan, "days": n})
    res = []
    for h in (1, 2, 3, 5, 10):
        S = R[R.h == h]
        case = S[(S.rise >= 1) & (S.cloc >= 0.75)]
        s = -case["ex"]
        r = tt(s, case["ts"]); r["h"] = h; r["group"] = "bigrise_strongclose short"
        res.append(r)
        weak = S[(S.rise <= -1)]
        s2 = -weak["ex"]; r2 = tt(s2, weak["ts"]); r2["h"] = h; r2["group"] = "bigfall short"
        res.append(r2)
        lowc = S[S.cloc <= 0.25]
        s3 = -lowc["ex"]; r3 = tt(s3, lowc["ts"]); r3["h"] = h; r3["group"] = "lowclose short"
        res.append(r3)
    out["short-signed excess by group,h"] = pd.DataFrame(res)
    # gradient: quintiles of rise and cloc on h=2 and h=5
    for h in (2, 5):
        S = R[R.h == h].copy()
        S["rq"] = pd.qcut(S["rise"], 5, labels=False, duplicates="drop")
        S["cq"] = pd.qcut(S["cloc"], 4, labels=False, duplicates="drop")
        out[f"h{h} excess mean (bp) by rise quintile x cloc quartile"] = (S.pivot_table(index="rq", columns="cq", values="ex", aggfunc="mean") * 1e4).round(0)
        out[f"h{h} by rise quintile"] = S.groupby("rq").agg(n=("ex", "size"), ex_bp=("ex", lambda v: v.mean() * 1e4), t=("ex", lambda v: v.mean() / (v.std() / np.sqrt(len(v)))), rise_mean=("rise", "mean"))
        S["r5q"] = pd.qcut(S["r5"], 5, labels=False, duplicates="drop")
        out[f"h{h} by 5d scaled return quintile"] = S.groupby("r5q").agg(n=("ex", "size"), ex_bp=("ex", lambda v: v.mean() * 1e4), t=("ex", lambda v: v.mean() / (v.std() / np.sqrt(len(v)))), r5_mean=("r5", "mean"))
    S = R[R.h == 2]
    case = S[(S.rise >= 1) & (S.cloc >= 0.75)]
    out["h2 case by coin"] = case.groupby("coin")["ex"].agg(["size", "mean"])
    out["h2 case by year"] = case.groupby("yr")["ex"].agg(["size", "mean"])
    out["corr rise/cloc vs ex by h (spearman)"] = R.groupby("h").apply(lambda g: pd.Series({"rise": stats.spearmanr(g.rise, g.ex)[0], "cloc": stats.spearmanr(g.cloc, g.ex)[0], "r5": stats.spearmanr(g.r5, g.ex, nan_policy="omit")[0], "n": len(g)}))
    return out

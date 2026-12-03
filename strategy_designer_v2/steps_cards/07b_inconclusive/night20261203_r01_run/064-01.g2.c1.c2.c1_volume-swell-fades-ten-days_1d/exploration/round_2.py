import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    hs = [3, 5, 10, 20]
    coinmean = {}
    for coin, wins in data["bars"].items():
        for h in hs:
            r = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    r.append(c[i + h] / c[i] - 1)
            coinmean[(coin, h)] = np.mean(r) if r else np.nan
    out = {}
    for h in hs:
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                v = b["volume"].astype(float)
                r30 = v.rolling(30).mean() / v.shift(30).rolling(30).mean() - 1
                r10 = v.rolling(10).mean() / v.shift(10).rolling(30).mean() - 1
                ret30 = pd.Series(c).pct_change(30)
                inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
                yr = pd.to_datetime(b["timestamp"]).dt.year
                for i in range(0, len(c) - h, h):
                    if not inreg.iloc[i]:
                        continue
                    rows.append({"coin": coin, "year": yr.iloc[i], "r30": r30.iloc[i], "r10": r10.iloc[i],
                                 "ret30": ret30.iloc[i],
                                 "ex": c[i + h] / c[i] - 1 - coinmean[(coin, h)]})
        df = pd.DataFrame(rows)
        s = df.dropna(subset=["r30"])
        g = s[s["r30"] > 0]; k = s[s["r30"] <= 0]
        out["h%d grown vs shrunk" % h] = pd.DataFrame({
            "n": [len(g), len(k)], "mean_ex": [g["ex"].mean(), k["ex"].mean()],
            "t": [stats.ttest_1samp(g["ex"], 0).statistic if len(g) > 2 else np.nan,
                  stats.ttest_1samp(k["ex"], 0).statistic if len(k) > 2 else np.nan]},
            index=["grown", "shrunk"])
        out["h%d spearman r30" % h] = "%.3f p=%.3f n=%d" % (*stats.spearmanr(s["r30"], s["ex"]), len(s))
        s2 = df.dropna(subset=["r10"])
        out["h%d spearman r10" % h] = "%.3f p=%.3f n=%d" % (*stats.spearmanr(s2["r10"], s2["ex"]), len(s2))
        if h == 10:
            s = s.copy()
            s["q"] = pd.qcut(s["r30"], 4, labels=False, duplicates="drop")
            out["h10 by r30 quartile"] = s.groupby("q").agg(r30=("r30", "mean"), ex=("ex", "mean"),
                                                             sd=("ex", "std"), n=("ex", "count"))
            g = g.copy()
            g["hot"] = g["ret30"] > g["ret30"].median()
            out["h10 grown, by own 30d return half"] = g.groupby("hot")["ex"].agg(["mean", "count", "std"])
            out["h10 grown by coin"] = g.groupby("coin")["ex"].agg(["mean", "count"])
            out["h10 grown by year"] = g.groupby("year")["ex"].agg(["mean", "count"])
            s2 = s2.copy()
            s2["q"] = pd.qcut(s2["r10"], 4, labels=False, duplicates="drop")
            out["h10 by r10 quartile"] = s2.groupby("q").agg(r10=("r10", "mean"), ex=("ex", "mean"), n=("ex", "count"))
    return out

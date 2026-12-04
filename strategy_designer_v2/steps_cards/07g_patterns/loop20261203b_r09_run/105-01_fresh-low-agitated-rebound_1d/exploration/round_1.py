import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            idx = np.arange(0, n - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            lr = np.log(c).diff()
            f = pd.DataFrame({
                "fwd": c.shift(-H) / c - 1,
                "r1": c / c.shift(1) - 1,
                "r5": c / c.shift(5) - 1,
                "r20": c / c.shift(20) - 1,
                "vol20": lr.rolling(20).std(),
                "dlow30": c / l.rolling(30).min() - 1,
                "dhigh30": c / h.rolling(30).max() - 1,
                "age_low": l.rolling(30).apply(lambda x: 29 - np.argmin(x), raw=True),
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "width": (h - l) / c,
                "volrel": b["volume"] / b["volume"].rolling(20).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"],
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            f["width_z"] = f["width"] / f["vol20"]
            f["r5z"] = f["r5"] / (f["vol20"] * np.sqrt(5))
            f["r20z"] = f["r20"] / (f["vol20"] * np.sqrt(20))
            f["r1z"] = f["r1"] / f["vol20"]
            f["coin"] = coin; f["win"] = w
            g = f.iloc[np.arange(0, n - H, H)]
            rows.append(g)
    d = pd.concat(rows)
    d = d[d["fa"]].dropna(subset=["fwd"])
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    out = {"n cases": len(d), "n days": d["day"].nunique(),
           "mean ex": d["ex"].mean(), "t ex": stats.ttest_1samp(d["ex"], 0).statistic,
           "mean total": d["fwd"].mean()}
    feats = ["age_low","r1","r5","r20","r1z","r5z","r20z","vol20","dlow30","dhigh30","clv","width","width_z","volrel","fc"]
    res = []
    for ft in feats:
        x = d[[ft, "ex"]].dropna()
        if len(x) < 30: continue
        q = pd.qcut(x[ft].rank(method="first"), 3, labels=False)
        top = x["ex"][q == 2]; bot = x["ex"][q == 0]
        rho = stats.spearmanr(x[ft], x["ex"])
        lin = stats.linregress(x[ft], x["ex"])
        res.append({"feat": ft, "n": len(x), "spearman": rho.correlation, "slope_t": lin.slope / lin.stderr,
                    "top_mean": top.mean(), "bot_mean": bot.mean(),
                    "welch_t": stats.ttest_ind(top, bot, equal_var=False).statistic})
    out["features"] = pd.DataFrame(res).round(4)
    out["by coin"] = d.groupby("coin")["ex"].agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    out["by year"] = d.groupby("year")["ex"].agg(["count", "mean"])
    out["by weekday"] = d.groupby("wd")["ex"].agg(["count", "mean"])
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; t["win"] = w; dd.append(t)
    dd = pd.concat(dd)
    dd["wd"] = pd.to_datetime(dd["day"]).dt.weekday
    dd2 = dd[dd["book_return"].abs() > 0]
    out["book by weekday"] = dd2.groupby("wd")["book_return"].agg(["count", "mean"])
    out["book by window"] = dd2.groupby("win")["book_return"].agg(["count", "mean", "sum"])
    return out

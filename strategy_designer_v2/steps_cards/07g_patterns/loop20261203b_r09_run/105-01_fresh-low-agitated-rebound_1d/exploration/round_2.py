import pandas as pd, numpy as np
from scipy import stats

def build(data, H):
    rows = []; drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values; n = len(b)
            idx = np.arange(0, n - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; n = len(b)
            lr = np.log(c).diff()
            f = pd.DataFrame({
                "fwd": c.shift(-H) / c - 1,
                "r1": c / c.shift(1) - 1,
                "vol20": lr.rolling(20).std(),
                "vol90": lr.rolling(90).std(),
                "age_low": l.rolling(30).apply(lambda x: 29 - np.argmin(x), raw=True),
                "dlow30": c / l.rolling(30).min() - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            f["r1z"] = f["r1"] / f["vol20"]
            f["vratio"] = f["vol20"] / f["vol90"]
            f["dlowz"] = f["dlow30"] / f["vol20"]
            f["coin"] = coin; f["win"] = w
            rows.append(f.iloc[np.arange(0, n - H, H)])
    d = pd.concat(rows)
    d = d[d["fa"]].dropna(subset=["fwd"])
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    return d

def dayt(x, ft):
    x = x[[ft, "ex", "day"]].dropna()
    if len(x) < 20: return (len(x), np.nan, np.nan)
    X = x[ft] - x[ft].mean(); y = x["ex"] - x["ex"].mean()
    b = (X * y).sum() / (X ** 2).sum()
    e = y - b * X
    s = (X * e).groupby(x["day"]).sum()
    G = len(s)
    se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
    return (len(x), G, b / se)

def explore(data):
    out = {}
    res = []
    for H in [1, 2, 3, 5, 10]:
        d = build(data, H)
        for ft in ["age_low", "r1z", "clv", "vol20", "vratio", "dlowz"]:
            n, G, t = dayt(d, ft)
            res.append({"H": H, "feat": ft, "n": n, "days": G, "t_dayclust": round(t, 2)})
    out["slope t by horizon (day clustered)"] = pd.DataFrame(res)
    d = build(data, 5)
    d["agebin"] = pd.cut(d["age_low"], [-1, 0, 3, 8, 15, 29])
    out["age bins H5"] = d.groupby("agebin")["ex"].agg(["count", "mean", "std"])
    d["up"] = d["r1"] > 0
    out["age bins x up day"] = d.groupby(["agebin", "up"])["ex"].agg(["count", "mean"])
    out["age slope by coin"] = pd.DataFrame({c: dayt(g, "age_low") for c, g in d.groupby("coin")}).T
    d["vq"] = pd.qcut(d["vratio"].rank(method="first"), 3, labels=False)
    out["vratio thirds"] = d.groupby("vq")["ex"].agg(["count", "mean"])
    # book's largest gain/loss days: position held and prior coin context
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; dd.append(t)
    dd = pd.concat(dd)
    dd = dd[dd["book_return"].abs() > 0].dropna(subset=["book_return"])
    q = dd["book_return"].quantile([0.05, 0.95])
    dd["prev_coin"] = dd.groupby("coin")["coin_return"].shift(1)
    out["book tails: prior day coin return"] = pd.DataFrame({
        "worst5%": [dd.loc[dd.book_return <= q.iloc[0], "prev_coin"].mean(), (dd.book_return <= q.iloc[0]).sum()],
        "best5%": [dd.loc[dd.book_return >= q.iloc[1], "prev_coin"].mean(), (dd.book_return >= q.iloc[1]).sum()],
        "all": [dd["prev_coin"].mean(), len(dd)]}, index=["mean prev coin ret", "n"])
    return out

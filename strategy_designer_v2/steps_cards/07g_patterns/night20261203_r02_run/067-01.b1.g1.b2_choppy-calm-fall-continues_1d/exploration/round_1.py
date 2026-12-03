import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            b["fwd"] = c.shift(-H) / c - 1
            b["r30"] = c / c.shift(30) - 1
            b["r10"] = c / c.shift(10) - 1
            b["r3"] = c / c.shift(3) - 1
            b["r1"] = c / c.shift(1) - 1
            lr = np.log(c).diff()
            b["vol20"] = lr.rolling(20).std()
            b["vol60"] = lr.rolling(60).std()
            b["volratio"] = b["vol20"] / b["vol60"]
            hi = b["high"].rolling(30).max(); lo = b["low"].rolling(30).min()
            b["pos30"] = (c - lo) / (hi - lo)
            b["ma50dev"] = c / c.rolling(50).mean() - 1
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"])
            b["rng"] = (b["high"] - b["low"]) / c
            b["rngz"] = b["rng"] / b["rng"].rolling(30).mean()
            b["volz"] = b["volume"] / b["volume"].rolling(30).mean()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["coin"] = coin; b["win"] = w
            b["grid"] = (np.arange(len(b)) % H) == 0
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # coin drift
    drift = df[df.grid].groupby("coin")["fwd"].mean()
    df["ex"] = df["fwd"] - df["coin"].map(drift)
    g = df[df.grid & df.cc & df.ex.notna()].copy()
    out = {"n choppy calm grid cases": len(g), "days": g.day.nunique(),
           "mean ex all cc": g.ex.mean(), "t": stats.ttest_1samp(g.ex, 0).statistic,
           "cases by coin": g.coin.value_counts()}
    def q(col, k=4):
        s = g.dropna(subset=[col])
        s = s.assign(qq=pd.qcut(s[col].rank(method="first"), k, labels=False))
        r = s.groupby("qq").agg(lo=(col, "min"), hi=(col, "max"), mean_ex=("ex", "mean"), n=("ex", "size"))
        r["t"] = s.groupby("qq")["ex"].apply(lambda x: x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan)
        sp = stats.spearmanr(s[col], s.ex)
        r.loc["spearman_rho"] = [np.nan, np.nan, sp.correlation, len(s), sp.pvalue]
        return r
    for col in ["r30", "r10", "r3", "r1", "vol20", "volratio", "pos30", "ma50dev", "clv", "rngz", "volz"]:
        out["q_" + col] = q(col)
    out["by weekday"] = g.groupby("wd")["ex"].agg(["mean", "size"])
    out["by year"] = g.groupby("yr")["ex"].agg(["mean", "size"])
    out["by window"] = g.groupby("win")["ex"].agg(["mean", "size"])
    # book on cc days
    d = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            d.append(x.assign(coin=coin, win=w))
    out["trades exit"] = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()]).groupby("coin")["net_profit_loss_percent"].agg(["mean", "size"])
    return out

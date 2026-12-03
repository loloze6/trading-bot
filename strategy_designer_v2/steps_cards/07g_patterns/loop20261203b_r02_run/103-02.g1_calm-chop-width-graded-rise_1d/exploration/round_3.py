import numpy as np
import pandas as pd

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            if len(b) < 30:
                continue
            b["ts"] = pd.to_datetime(b["timestamp"], utc=True, errors="coerce")
            rng = (b["high"] - b["low"]).abs()
            b["width"] = rng / rng.rolling(20, min_periods=20).mean() - 1
            b["upwick"] = (b["high"] - b[["open", "close"]].max(axis=1)) / rng.replace(0, np.nan)
            b["dnwick"] = (b[["open", "close"]].min(axis=1) - b["low"]) / rng.replace(0, np.nan)
            b["w5"] = rng.rolling(5).mean() / rng.rolling(20, min_periods=20).mean() - 1
            for h in [1, 3, 5, 10, 20]:
                b[f"fwd{h}"] = b["close"].shift(-h) / b["close"] - 1
                b[f"grid{h}"] = (np.arange(len(b)) % h) == 0
            b["coin"] = coin
            b["day"] = b["ts"].dt.floor("D")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    for h in [1, 3, 5, 10, 20]:
        d = df[df[f"grid{h}"]].dropna(subset=[f"fwd{h}"]).groupby("coin")[f"fwd{h}"].mean()
        df[f"ex{h}"] = df[f"fwd{h}"] - df.coin.map(d)
    cc = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")].copy()

    def slope_t(t, xcol, ycol):
        t = t.dropna(subset=[xcol, ycol])
        if len(t) < 20:
            return pd.Series({"slope": np.nan, "t": np.nan, "n": len(t), "days": 0})
        x = t[xcol] - t[xcol].mean(); y = t[ycol]
        b = (x * (y - y.mean())).sum() / (x ** 2).sum()
        e = y - y.mean() - b * x
        r = (x * e).groupby(t["day"]).sum()
        se = np.sqrt((r ** 2).sum()) / (x ** 2).sum()
        return pd.Series({"slope": b, "t": b / se, "n": len(t), "days": t.day.nunique()})

    res = {}
    for h in [1, 3, 5, 10, 20]:
        s = cc[cc[f"grid{h}"]]
        for col in ["width", "w5", "upwick", "dnwick"]:
            res[f"{col}_h{h}"] = slope_t(s, col, f"ex{h}")
    out["slopes"] = pd.DataFrame(res).T.round(4)
    # width terciles at h10 and h20: mean excess and total
    for h in [10, 20]:
        s = cc[cc[f"grid{h}"]].dropna(subset=["width", f"ex{h}"]).copy()
        s["wq"] = pd.qcut(s.width.rank(method="first"), 3, labels=["narrow", "mid", "wide"])
        out[f"wq_h{h}"] = s.groupby("wq").agg(ex=(f"ex{h}", "mean"), fwd=(f"fwd{h}", "mean"), n=(f"ex{h}", "size")).round(4)
    # upwick terciles at h1 (every bar, day-clustered t)
    s = cc.dropna(subset=["upwick", "ex1"]).copy()
    s["uq"] = pd.qcut(s.upwick.rank(method="first"), 5, labels=False)
    def ct(x):
        dd = s.loc[x.index, "day"]; m = x.mean()
        se = np.sqrt(((x - m).groupby(dd).sum() ** 2).sum()) / len(x)
        return m / se
    r = s.groupby("uq")["ex1"].agg(["mean", "count"])
    r["t"] = s.groupby("uq")["ex1"].apply(ct)
    out["upwick_q_h1"] = r.round(4)
    return out

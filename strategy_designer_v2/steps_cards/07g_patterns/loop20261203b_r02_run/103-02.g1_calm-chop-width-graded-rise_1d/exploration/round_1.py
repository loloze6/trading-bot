import numpy as np
import pandas as pd
from scipy import stats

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
            b["clv"] = ((b["close"] - b["low"]) / rng.replace(0, np.nan))  # close location 0..1
            b["ret1"] = b["close"].pct_change()
            b["ret5p"] = b["close"] / b["close"].shift(5) - 1
            b["ret20p"] = b["close"] / b["close"].shift(20) - 1
            b["vol_ratio"] = b["volume"] / b["volume"].rolling(20, min_periods=20).mean()
            b["fwd5"] = b["close"].shift(-5) / b["close"] - 1
            b["fwd1"] = b["close"].shift(-1) / b["close"] - 1
            b["fwd10"] = b["close"].shift(-10) / b["close"] - 1
            b["sd20"] = b["ret1"].rolling(20, min_periods=20).std()
            b["upwick"] = (b["high"] - b[["open", "close"]].max(axis=1)) / rng.replace(0, np.nan)
            b["dnwick"] = (b[["open", "close"]].min(axis=1) - b["low"]) / rng.replace(0, np.nan)
            b["grid5"] = (np.arange(len(b)) % 5) == 0
            b["coin"] = coin
            b["win"] = w
            b["dow"] = b["ts"].dt.dayofweek
            b["year"] = b["ts"].dt.year
            b["day"] = b["ts"].dt.floor("D")
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b[["coin", "win", "day", "year", "dow", "width", "clv", "ret1", "ret5p", "ret20p",
                           "vol_ratio", "fwd5", "fwd1", "fwd10", "sd20", "upwick", "dnwick", "grid5",
                           "regime_trend", "regime_agitation", "alloc"]])
    df = pd.concat(rows, ignore_index=True)
    # coin drift on grid over all windows
    g = df[df.grid5 & df.fwd5.notna()]
    drift = g.groupby("coin")["fwd5"].mean()
    df["ex5"] = df["fwd5"] - df["coin"].map(drift)
    cc = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")]
    s = cc[cc.grid5 & cc.ex5.notna() & cc.width.notna()].copy()
    out["n_cases_cc_grid"] = int(len(s))
    out["n_days"] = int(s.day.nunique())

    def tday(x):
        d = x.groupby(s.loc[x.index, "day"]).sum()
        n = len(x)
        # day-clustered mean t
        se = np.sqrt(((d - x.mean() * x.groupby(s.loc[x.index, "day"]).count()) ** 2).sum()) / n
        return x.mean() / se if se > 0 else np.nan

    def quint(col, q=5):
        t = s.dropna(subset=[col]).copy()
        t["qq"] = pd.qcut(t[col].rank(method="first"), q, labels=False)
        r = t.groupby("qq").agg(mean_x=(col, "mean"), ex5=("ex5", "mean"), fwd5=("fwd5", "mean"), n=("ex5", "size"))
        r["t"] = t.groupby("qq")["ex5"].apply(lambda x: x.mean() / (x.std() / np.sqrt(len(x))))
        return r.round(4)

    for col in ["width", "clv", "ret1", "ret5p", "ret20p", "vol_ratio", "sd20", "upwick", "dnwick"]:
        out["q_" + col] = quint(col)
    # width x direction
    s["wq"] = pd.qcut(s.width.rank(method="first"), 3, labels=["narrow", "mid", "wide"])
    s["dir"] = np.where(s.ret1 > 0, "up", "down")
    out["width_x_dir"] = s.groupby(["wq", "dir"])["ex5"].agg(["mean", "count"]).round(4)
    s["cl3"] = pd.qcut(s.clv.rank(method="first"), 3, labels=["lowclose", "midclose", "highclose"])
    out["width_x_clv"] = s.groupby(["wq", "cl3"])["ex5"].agg(["mean", "count"]).round(4)
    out["by_coin"] = s.groupby("coin")["ex5"].agg(["mean", "count"]).round(4)
    out["by_year"] = s.groupby("year")["ex5"].agg(["mean", "count"]).round(4)
    out["by_dow_all_cc_fwd1"] = cc.dropna(subset=["fwd1"]).groupby("dow")["fwd1"].agg(["mean", "count"]).round(4)
    out["cc_mean_fwd5_vs_all"] = pd.Series({"cc_ex5": s.ex5.mean(), "cc_fwd5": s.fwd5.mean(),
                                            "all_grid_fwd5": g.fwd5.mean()}).round(4)
    # book: daily returns in regime by position
    return out

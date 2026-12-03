import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            v = b["postRebalance_total_value"]
            b["book_next"] = v.shift(-1) / v - 1
            b["coin_next"] = c.shift(-1) / c - 1
            b["fwd3"] = c.shift(-3) / c - 1
            b["r1"] = c.pct_change()
            b["rng"] = (b["high"] - b["low"]) / c
            b["sd20"] = b["r1"].rolling(20).std()
            b["ratio"] = b["rng"] / b["sd20"]
            b["rise20"] = c / c.shift(20) - 1
            b["rise5"] = c / c.shift(5) - 1
            b["dd20"] = c / c.rolling(20).max() - 1
            # regime age within window
            g = (b["inreg"] != b["inreg"].shift()).cumsum()
            b["age"] = b.groupby(g).cumcount()
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos_i"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B["inreg"] & B["book_next"].notna()].copy()
    out = {}
    # book daily on regime days
    daily = R.groupby(["win", "timestamp"])["book_next"].mean().reset_index().sort_values(["win", "timestamp"])
    chain = (1 + daily["book_next"]).cumprod()
    dd = chain / chain.cummax() - 1
    daily["dd"] = dd.values
    out["book_mean_sd_n"] = pd.Series({"mean": daily.book_next.mean(), "sd": daily.book_next.std(), "n": len(daily), "maxdd": dd.min()})
    out["book_by_window"] = daily.groupby("win")["book_next"].agg(["mean", "sum", "count", "min"])
    # worst days and features of coins on them
    worst = daily.nsmallest(15, "book_next")[["win", "timestamp"]]
    W = R.merge(worst, on=["win", "timestamp"])
    out["worst_days_coin_features"] = W[["coin", "win", "pos", "coin_next", "book_next", "rise20", "rise5", "dd20", "ratio", "r1", "age"]].describe().T[["mean", "50%", "min", "max"]]
    out["all_regime_features"] = R[["pos", "coin_next", "rise20", "rise5", "dd20", "ratio", "r1", "age"]].describe().T[["mean", "50%", "min", "max"]]
    # 3-day grid cases on regime bars with forecast>0
    mean3 = {}
    for coin, wins in data["bars"].items():
        s = []
        for w, b in wins.items():
            c = b["close"].reset_index(drop=True)
            idx = np.arange(0, len(c) - 3, 3)
            s += list(c.values[idx + 3] / c.values[idx] - 1)
        mean3[coin] = np.mean(s)
    G = R[(R["pos_i"] % 3 == 0) & R["fwd3"].notna()].copy()
    G["ex3"] = G["fwd3"] - G["coin"].map(mean3)
    out["grid_n"] = len(G)
    def tab(col, q=4):
        G["_b"] = pd.qcut(G[col], q, duplicates="drop")
        t = G.groupby("_b", observed=True).agg(n=("fwd3", "size"), fwd3=("fwd3", "mean"), ex3=("ex3", "mean"), sd=("fwd3", "std"), fc=("forecast", "mean"))
        t["t"] = t["fwd3"] / (t["sd"] / np.sqrt(t["n"]))
        return t
    out["by_rise20"] = tab("rise20")
    out["by_rise5"] = tab("rise5")
    out["by_dd20"] = tab("dd20")
    out["by_ratio"] = tab("ratio")
    out["by_age"] = tab("age")
    out["by_r1"] = tab("r1")
    out["by_year"] = G.groupby("year").agg(n=("fwd3", "size"), fwd3=("fwd3", "mean"), ex3=("ex3", "mean"))
    out["by_coin"] = G.groupby("coin").agg(n=("fwd3", "size"), fwd3=("fwd3", "mean"), ex3=("ex3", "mean"), pos=("pos", "mean"))
    # book daily return grouped by coin's previous features (coin-day level)
    R["_b"] = pd.qcut(R["rise20"], 4, duplicates="drop")
    out["coinday_book_by_rise20"] = R.groupby("_b", observed=True).agg(n=("book_next", "size"), book=("book_next", "mean"), sd=("book_next", "std"), pos=("pos", "mean"))
    R["_b"] = pd.qcut(R["dd20"], 4, duplicates="drop")
    out["coinday_book_by_dd20"] = R.groupby("_b", observed=True).agg(n=("book_next", "size"), book=("book_next", "mean"), sd=("book_next", "std"), pos=("pos", "mean"))
    return out

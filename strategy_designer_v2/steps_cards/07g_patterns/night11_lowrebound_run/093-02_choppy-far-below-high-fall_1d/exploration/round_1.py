import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            hi30 = c.rolling(30, min_periods=30).max()
            dist = (c / hi30 - 1) * 100
            tr60 = (c / c.shift(60) - 1) * 100
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            vol_rank = vol30.rolling(180, min_periods=60).apply(lambda x: (x <= x[-1]).mean(), raw=True)
            ret5_past = (c / c.shift(5) - 1) * 100
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "dist": dist, "tr60": tr60, "volr": vol_rank, "past5": ret5_past,
                               "fwd": fwd, "fwd1": fwd1, "r1": r1,
                               "alloc": b["postRebalance_current_allocation"].astype(float),
                               "fc": b["forecast"].astype(float)})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["drift"] = A.groupby("coin")["fwd"].transform(lambda s: s[A.loc[s.index, "pos"] % H == 0].mean())
    A["ex"] = A["fwd"] - A["drift"]
    G = A[(A["pos"] % H == 0)].dropna(subset=["fwd", "dist", "tr60"]).copy()
    G["trend"] = np.where(G["tr60"] > 10, "rising", np.where(G["tr60"] < -10, "falling", "choppy"))
    G["dq"] = G.groupby("trend")["dist"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out = {}
    def summ(g):
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_ex%": g["ex"].mean()*100,
                          "t": g["ex"].mean()/(g["ex"].std()/np.sqrt(len(g))) if len(g) > 2 else np.nan,
                          "mean_dist": g["dist"].mean()})
    out["by_trend_distQ"] = G.groupby(["trend", "dq"]).apply(summ)
    # regression slope by trend and by agitation
    res = []
    for (tr, ag), g in G.dropna(subset=["volr"]).assign(ag=lambda d: np.where(d["volr"] > 0.5, "agit", "calm")).groupby(["trend", "ag"]):
        if len(g) > 30:
            s = stats.linregress(g["dist"], g["ex"])
            res.append({"trend": tr, "ag": ag, "n": len(g), "slope_per%": s.slope*100, "t": s.slope/s.stderr})
    out["slope_dist_by_profile"] = pd.DataFrame(res)
    # past 5-day return as predictor by trend
    G["pq"] = G.groupby("trend")["past5"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["by_trend_past5Q"] = G.groupby(["trend", "pq"]).apply(summ)
    # daily: weekday effect on next-day return
    D = A.dropna(subset=["fwd1"])
    out["weekday_next1"] = D.groupby("wd")["fwd1"].agg(["count", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))])
    # book daily returns by window
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bk.append(d.assign(coin=coin, win=w))
    B = pd.concat(bk)
    out["book_by_win"] = B.groupby("win").agg(book_mean=("book_return", "mean"), coin_mean=("coin_return", "mean"), n=("book_return", "count"))
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for w, t in ws.items() if len(t)])
    out["trades"] = T.groupby("side")["net_profit_loss_percent"].agg(["count", "mean", "median"])
    return out

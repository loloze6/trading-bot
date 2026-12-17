def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["ret1"] = b["close"].pct_change()
            b["nxt"] = b["close"].shift(-1) / b["close"] - 1
            b["sd20"] = b["ret1"].rolling(20).std()
            b["fallz"] = (b["ret1"] / b["sd20"]).shift(2)
            b["slide2"] = (b["close"] / b["close"].shift(2) - 1) / b["sd20"]
            for h in (3, 5, 10, 15, 20):
                b["r%d" % h] = b["close"].shift(-h) / b["close"] - 1
            b["r10_20"] = b["close"].shift(-20) / b["close"].shift(-10) - 1
            b["past20"] = b["close"] / b["close"].shift(20) - 1
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["contrib"] = b["pos"] * b["nxt"]
            b["coin"] = coin; b["wnum"] = int(w[1:])
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["i"] = np.arange(len(b))
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    R = A[A["inreg"]].copy()
    # drift per coin, 10 and 20 day on grid
    dr = {}
    for h in (5, 10, 20):
        g = A[A["i"] % h == 0]
        dr[h] = g.groupby("coin")["r%d" % h].mean()
    for h in (5, 10, 20):
        R["u%d" % h] = -(R["r%d" % h] - R["coin"].map(dr[h]))
    R["sharp"] = R["fallz"] <= -2
    R["slidecase"] = R["sharp"] & (R["slide2"] < 0)
    R["slidenosharp"] = (~R["sharp"]) & (R["slide2"] < -1)
    def summ(m, col):
        s = R.loc[m, col].dropna()
        return pd.Series({"n": len(s), "mean": s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan, "share>0": (s > 0).mean()})
    tab = {}
    for nm, m in [("sharp+slide", R["slidecase"]), ("sharp+rebound", R["sharp"] & (R["slide2"] >= 0)),
                  ("slide<-1 no sharp", R["slidenosharp"]), ("all regime", R["fallz"].notna())]:
        for h in (5, 10, 20):
            tab[(nm, h)] = summ(m, "u%d" % h)
    out["short unusual move by group and horizon (overlapping bars)"] = pd.DataFrame(tab).T
    # second ten days after slide cases
    s = R.loc[R["slidecase"], "r10_20"].dropna()
    out["slide cases: short return days 10-20"] = pd.Series({"n": len(s), "mean": -s.mean(), "share>0": (s < 0).mean()})
    # deepest fall episode: per coin contributions on the w9 / w8 2018 falls
    R["day"] = pd.to_datetime(R["timestamp"]).dt.floor("D")
    bk = R.groupby(["wnum", "day"])["contrib"].mean().reset_index().sort_values(["wnum", "day"])
    v = (1 + bk["contrib"]).cumprod().values
    bk["dd"] = v / np.maximum.accumulate(v) - 1
    k = int(np.argmin(bk["dd"].values))
    # window of 15 days ending at trough
    days = set(bk["day"].iloc[max(0, k - 14):k + 1])
    E = R[R["day"].isin(days)]
    out["deepest fall: per coin contrib sum, days in pos, coin return"] = E.groupby("coin").agg(
        contrib=("contrib", "sum"), dpos=("pos", lambda p: (p != 0).sum()), coinret=("nxt", "sum"))
    # entries: features vs outcome
    A["prevpos"] = A.groupby(["coin", "wnum"])["pos"].shift(1).fillna(0)
    ent = A[(A["pos"] < 0) & (A["prevpos"] >= 0)].copy()
    ent["short10"] = -ent["r10"]; ent["short20"] = -ent["r20"]; ent["short3"] = -ent["r3"]
    out["entries detail"] = ent[["coin", "year", "fallz", "slide2", "past20", "pos", "short3", "short10", "short20"]].round(3).reset_index(drop=True)
    # trades by duration
    trs = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; trs.append(t)
    T = pd.concat(trs, ignore_index=True)
    T["days"] = T["duration_minutes"] / 1440
    T["full"] = T["days"] >= 10
    out["trades by full hold"] = T.groupby("full")["net_profit_loss_percent"].agg(["count", "mean", "sum"])
    return out

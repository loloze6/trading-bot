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
            b["z1"] = b["ret1"] / b["sd20"]
            b["fallz"] = b["z1"].shift(2)
            b["slide2"] = (b["close"] / b["close"].shift(2) - 1) / b["sd20"]
            b["r10"] = b["close"].shift(-10) / b["close"] - 1
            b["past10"] = b["close"] / b["close"].shift(10) - 1
            b["past20z"] = (b["close"] / b["close"].shift(20) - 1) / (b["sd20"] * np.sqrt(20))
            b["ma200gap"] = np.nan
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["contrib"] = b["pos"] * b["nxt"]
            b["coin"] = coin; b["win"] = w
            b["wnum"] = int(w[1:]); b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["i"] = np.arange(len(b))
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    R = A[A["inreg"]].copy()
    # book daily on regime days
    R["day"] = pd.to_datetime(R["timestamp"]).dt.floor("D")
    bk = R.groupby(["wnum", "day"]).agg(book=("contrib", "mean"), hold=("nxt", "mean"),
                                         n=("coin", "count")).reset_index().sort_values(["wnum", "day"])
    bk = bk.dropna(subset=["book"])
    v = (1 + bk["book"]).cumprod().values
    peak = np.maximum.accumulate(v)
    dd = v / peak - 1
    bk["dd"] = dd
    out["book days, mean bps, sd bps, maxdd"] = pd.Series({"days": len(bk), "mean_bps": bk["book"].mean() * 1e4,
        "sd_bps": bk["book"].std() * 1e4, "maxdd": dd.min(), "final": v[-1]})
    # identify drawdown episodes
    ep = []
    inside = False
    for k in range(len(bk)):
        if dd[k] < 0 and not inside:
            inside = True; st = k
        if inside and (dd[k] == 0 or k == len(bk) - 1):
            seg = bk.iloc[st:k + 1]
            ep.append({"start_w": seg["wnum"].iloc[0], "end_w": seg["wnum"].iloc[-1], "days": len(seg),
                       "depth": seg["dd"].min(), "year": seg["day"].iloc[0].year,
                       "hold_sum": seg["hold"].sum()})
            inside = False
    E = pd.DataFrame(ep).sort_values("depth").head(8)
    out["deepest falls"] = E
    # per year book
    bk["year"] = bk["day"].dt.year
    out["book by year"] = bk.groupby("year").agg(days=("book", "size"), sum_book=("book", "sum"),
                                                 sum_hold=("hold", "sum"))
    # cases: entry bars where pos goes from 0 to <0
    A["prevpos"] = A.groupby(["coin", "win"])["pos"].shift(1).fillna(0)
    ent = A[(A["pos"] < 0) & (A["prevpos"] >= 0)].copy()
    # path: max rise in first 3 days, then remaining
    ent["r3"] = [A.loc[j + 3, "close"] / A.loc[j, "close"] - 1 if (j + 3 in A.index and A.loc[j + 3, "win"] == A.loc[j, "win"] and A.loc[j + 3, "coin"] == A.loc[j, "coin"]) else np.nan for j in ent.index]
    out["entries n"] = len(ent)
    ent["short10"] = -ent["r10"]
    ent["fall_bin"] = pd.cut(ent["fallz"], [-99, -3, -2.5, -2, 0])
    ent["slide_bin"] = pd.cut(ent["slide2"], [-99, -2, -1, -0.5, 0, 99])
    ent["past20_bin"] = pd.qcut(ent["past20z"], 3)
    g = lambda col: ent.groupby(col, observed=True)["short10"].agg(["count", "mean", "median", lambda s: (s > 0).mean()])
    out["short10 by fall size"] = g("fall_bin")
    out["short10 by slide"] = g("slide_bin")
    out["short10 by past20z"] = g("past20_bin")
    out["short10 by year"] = g("year")
    out["short10 by coin"] = g("coin")
    # trades
    trs = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; trs.append(t)
    T = pd.concat(trs, ignore_index=True)
    T["days"] = T["duration_minutes"] / 1440
    out["trades"] = T[["net_profit_loss_percent", "profit_loss_percent", "days"]].describe()
    out["worst trades"] = T.sort_values("net_profit_loss_percent")[["coin", "net_profit_loss_percent", "days", "entry_forecast"]].head(10).reset_index(drop=True)
    # after 3 days adverse: does it keep rising?
    ent["adv3"] = ent["r3"] > 0.03
    ent["rest7"] = [A.loc[j + 10, "close"] / A.loc[j + 3, "close"] - 1 if (j + 10 in A.index and A.loc[j + 10, "win"] == A.loc[j, "win"] and A.loc[j + 10, "coin"] == A.loc[j, "coin"]) else np.nan for j in ent.index]
    out["rest7 short by 3-day adverse"] = ent.groupby("adv3")["rest7"].agg(["count", lambda s: -s.mean()])
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []; drift = {}
    for coin, wins in data["bars"].items():
        allf = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - 3, 3):
                allf.append(c[i + 3] / c[i] - 1)
        drift[coin] = np.mean(allf)
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]) / b["close"]
            b["r3"] = rng.rolling(3).mean() / rng.rolling(20).mean() - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret3p"] = b["close"] / b["close"].shift(3) - 1
            b["ret5p"] = b["close"] / b["close"].shift(5) - 1
            b["vol20"] = b["close"].pct_change().rolling(20).std()
            b["z3"] = b["ret3p"] / (b["vol20"] * np.sqrt(3))
            b["fwd3"] = b["close"].shift(-3) / b["close"] - 1
            b["g"] = np.arange(len(b)) % 3
            b["coin"] = coin; b["win"] = w
            b["cc"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"]
            b["fc"] = b["forecast"]
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","win","r3","ret20","ret3p","ret5p","z3","fwd3","g","cc","alloc","fc","yr"]])
    df = pd.concat(rows, ignore_index=True)
    df["ex3"] = df["fwd3"] - df["coin"].map(drift)
    cc = df[df.cc].dropna(subset=["ex3","z3","r3","ret20"])
    # robustness over the three grid offsets
    res = {}
    for off in [0, 1, 2]:
        s = cc[cc.g == off]
        for x in ["z3", "ret3p", "ret5p", "r3"]:
            r = stats.linregress(s[x], s["ex3"])
            res[(off, x)] = {"n": len(s), "t": r.slope / r.stderr}
    out["offset_slopes"] = pd.DataFrame(res).T
    g0 = cc[cc.g == 0].copy()
    g0["zq"] = pd.qcut(g0["z3"], 3, labels=False)
    out["z3_terc_mean_ex"] = g0.groupby("zq")["ex3"].agg(["count", "mean", "std"])
    out["z3_terc_by_coin"] = g0.groupby(["coin", "zq"])["ex3"].mean().unstack()
    out["z3_terc_by_year"] = g0.groupby(["yr", "zq"])["ex3"].mean().unstack()
    # book: forecast level in position vs next-3 return
    pos = df[df.cc & (df.alloc > 0) & (df.g == 0)].dropna(subset=["ex3"])
    pos["fq"] = pd.qcut(pos["fc"].rank(method="first"), 3, labels=False)
    out["held_fc_terc"] = pos.groupby("fq")["ex3"].agg(["count", "mean"])
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin))
    tr = pd.concat(tr, ignore_index=True)
    tr["eq"] = pd.qcut(tr["entry_forecast"].rank(method="first"), 3, labels=False)
    out["trades_by_entry_fc"] = tr.groupby("eq")["net_profit_loss_percent"].agg(["count", "mean", "median"])
    out["trades_by_coin"] = tr.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean"])
    out["trade_days_median"] = float(tr["duration_minutes"].median() / 1440)
    # book daily returns: largest gains/losses context
    d = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            d.append(x.assign(coin=coin))
    d = pd.concat(d, ignore_index=True).dropna(subset=["book_return"])
    act = d[d.book_return.abs() > 1e-9]
    out["book_active_days"] = len(act)
    out["book_top_bottom_share"] = pd.Series({
        "sum_all": act.book_return.sum(),
        "sum_top10": act.book_return.nlargest(10).sum(),
        "sum_bottom10": act.book_return.nsmallest(10).sum()})
    return out

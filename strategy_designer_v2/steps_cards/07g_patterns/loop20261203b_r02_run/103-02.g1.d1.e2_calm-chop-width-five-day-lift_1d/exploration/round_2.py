def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    frames = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = b["high"] - b["low"]
            b["rr"] = rng / rng.rolling(20, min_periods=10).mean()
            b["clv"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["r1"] = b["close"].pct_change()
            b["vol20"] = b["r1"].rolling(20, min_periods=10).std()
            b["z1"] = b["r1"] / b["vol20"].shift(1)
            for H in (3, 5, 10):
                b[f"fwd{H}"] = b["close"].shift(-H) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            frames.append(b)
    d = pd.concat(frames, ignore_index=True)
    # drift per coin per horizon on grid
    for H in (3, 5, 10):
        g = d[d["pos"] % H == 0]
        dr = g.groupby("coin")[f"fwd{H}"].mean()
        sd = g.groupby("coin")[f"fwd{H}"].std()
        d[f"ex{H}"] = d[f"fwd{H}"] - d["coin"].map(dr)
        d[f"exn{H}"] = d[f"ex{H}"] / d["coin"].map(sd)
    cc = d[(d["regime_trend"] == "choppy") & (d["regime_agitation"] == "calm")].copy()
    out["cc_bars_all"] = len(cc)
    # robustness over grid offsets, H=5
    res = {}
    for H in (3, 5, 10):
        for off in range(H):
            s = cc[(cc["pos"] % H) == off]
            for v in ["rr", "clv"]:
                ss = s[[v, f"exn{H}"]].dropna()
                if len(ss) > 20:
                    lr = stats.linregress(ss[v], ss[f"exn{H}"])
                    res[f"H{H}_o{off}_{v}"] = {"slope": lr.slope, "t": lr.slope / lr.stderr, "n": len(ss)}
    out["slopes_by_offset"] = pd.DataFrame(res).T.round(3)
    # 2D rr x direction (all bars, overlapping -> just means, report n)
    cc["wide"] = pd.qcut(cc["rr"], 3, labels=False)
    cc["clv3"] = pd.qcut(cc["clv"], 3, labels=False)
    g5 = cc[cc["pos"] % 5 == 0]
    def summ(df, key, col="ex5"):
        g = df.groupby(key)[col]
        return pd.DataFrame({"n": g.size(), "mean": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(4)
    out["grid5_rr3_x_clv3"] = summ(g5, ["wide", "clv3"])
    out["allbars_rr3_x_clv3_ex5_mean"] = cc.groupby(["wide", "clv3"])["ex5"].mean().unstack().round(4)
    out["allbars_rr3_ex10"] = cc.groupby("wide")["ex10"].agg(["size", "mean"]).round(4)
    out["allbars_rr3_by_year_ex5"] = cc.groupby(["yr", "wide"])["ex5"].mean().unstack().round(4)
    out["allbars_rr3_by_coin_ex5"] = cc.groupby(["coin", "wide"])["ex5"].mean().unstack().round(4)
    # book: largest gains/losses days
    days = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            x = dd.copy(); x["coin"] = coin; days.append(x)
    D = pd.concat(days)
    D = D.dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    out["book_days_nonzero"] = len(D)
    q = D["book_return"].quantile([0.05, 0.95])
    out["book_ret_q"] = q.round(4)
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()])
    out["trades_n"] = len(T)
    T["ef_q"] = pd.qcut(T["entry_forecast"], 3, labels=False, duplicates="drop")
    out["trades_by_entry_forecast"] = T.groupby("ef_q")["net_profit_loss_percent"].agg(["size", "mean", "median"]).round(3)
    out["trades_dur_days_mean"] = round(T["duration_minutes"].mean() / 1440, 2)
    return out

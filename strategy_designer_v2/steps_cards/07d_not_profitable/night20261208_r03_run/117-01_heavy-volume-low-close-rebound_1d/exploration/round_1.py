def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].values
            n = len(b)
            vol = b["volume"]
            vm = vol.shift(1).rolling(20, min_periods=20).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = (b["high"] - b["close"]) / rng
            vr = vol / vm
            r1 = b["close"].pct_change()
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(n), "cl": cl, "vr": vr,
                              "x": cl * vr, "r1": r1,
                              "r5p": b["close"] / b["close"].shift(5) - 1,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "alloc": b["postRebalance_current_allocation"]})
            for h in [1, 2, 3, 5, 10]:
                d[f"f{h}"] = pd.Series(c).shift(-h).values / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # coin drift per horizon on grid
    drift = {}
    for h in [1, 2, 3, 5, 10]:
        g = D[D["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in [1, 2, 3, 5, 10]:
        D[f"e{h}"] = D[f"f{h}"] - D["coin"].map(drift[h])
    down = D[(D["r1"] < 0) & D["x"].notna()].copy()
    down["q"] = down.groupby("coin")["x"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    res = []
    for h in [1, 2, 3, 5, 10]:
        for q in range(5):
            s = down[(down["q"] == q)][[f"e{h}", f"f{h}"]].dropna()
            res.append({"h": h, "q": q, "n": len(s), "excess%": 100*s[f"e{h}"].mean(),
                        "total%": 100*s[f"f{h}"].mean(),
                        "t": stats.ttest_1samp(s[f"e{h}"], 0).statistic})
    out["down quintile by horizon (overlapping h>1)"] = pd.DataFrame(res).round(3)
    # up-day heavy volume mirror
    up = D[(D["r1"] > 0) & D["vr"].notna()].copy()
    up["q"] = up.groupby("coin")["vr"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
    out["up days by volume quintile, e1/e3%"] = up.groupby("q")[["e1", "e3"]].mean().mul(100).round(3)
    # regime split for top quintile vs all down vs all days
    D["reg"] = D["trend"].astype(str) + "_" + D["agit"].astype(str)
    down["reg"] = down["trend"].astype(str) + "_" + down["agit"].astype(str)
    t = down[down["q"] == 4].groupby("reg").agg(n=("e1", "size"), top_e1=("e1", "mean"), top_e3=("e3", "mean"))
    t["alldays_e1"] = D.groupby("reg")["e1"].mean()
    t["alldays_e3"] = D.groupby("reg")["e3"].mean()
    t["downq0-3_e1"] = down[down["q"] < 4].groupby("reg")["e1"].mean()
    for c_ in ["top_e1", "top_e3", "alldays_e1", "alldays_e3", "downq0-3_e1"]:
        t[c_] = (t[c_] * 100).round(3)
    out["regime: top quintile vs others"] = t
    # sharpness of fall: r1 size interacting
    down["fallq"] = down.groupby("coin")["r1"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["top-x by fall tercile (0=deepest) e1,e3 %"] = down[down["q"] == 4].groupby("fallq")[["e1", "e3"]].mean().mul(100).round(3)
    out["all down by fall tercile e1,e3 %"] = down.groupby("fallq")[["e1", "e3"]].mean().mul(100).round(3)
    # book: daily returns, drawdowns by regime
    dd = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            dd.append(d.assign(coin=coin, w=w))
    Dd = pd.concat(dd)
    br = Dd.groupby(["w", "day"])["book_return"].mean().dropna()
    cr = Dd.groupby(["w", "day"])["coin_return"].mean().dropna()
    out["book mean bps / hold mean bps"] = f"{1e4*br.mean():.2f} / {1e4*cr.mean():.2f}; book sd {100*br.std():.3f}% hold sd {100*cr.std():.3f}%"
    out["book by window mean bps"] = (br.groupby(level=0).mean()*1e4).round(2)
    # trades
    tr = pd.concat([t_.assign(coin=c) for c, ws in data["trades"].items() for t_ in ws.values()])
    out["trades"] = f"n {len(tr)}, mean gross {tr['profit_loss_percent'].mean():.3f}, mean net {tr['net_profit_loss_percent'].mean():.3f}, median dur h {tr['duration_minutes'].median()/60:.1f}"
    # allocation in position by regime and next-day coin returns
    D["pnl"] = D["alloc"] * D["f1"]
    out["position pnl by regime bps (sum alloc*f1 / coin-days)"] = (D.groupby("reg")["pnl"].agg(["mean", "size"]).assign(mean=lambda x: x["mean"]*1e4)).round(2)
    return out

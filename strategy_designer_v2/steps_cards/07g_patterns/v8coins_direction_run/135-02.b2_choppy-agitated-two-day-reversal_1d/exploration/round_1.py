def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            r2 = c / c.shift(2) - 1
            z = r2 / (sd * np.sqrt(2))
            for h in (3, 5, 10, 20):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["z"] = z
            b["r5"] = c / c.shift(5) - 1
            b["z5"] = b["r5"] / (sd * np.sqrt(5))
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["reg"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            b["alloc"] = b["postRebalance_current_allocation"]
            rows.append(b[["coin", "win", "pos", "z", "z5", "f3", "f5", "f10", "f20", "reg", "alloc", "forecast"]])
    df = pd.concat(rows, ignore_index=True)
    out = {}
    # 10-day grid
    g = df[(df.pos % 10 == 0)].dropna(subset=["z", "f10"]).copy()
    hold = g.groupby("coin")["f10"].mean()
    g["ex10"] = g["f10"] - g["coin"].map(hold)
    g["dir"] = -np.sign(g["z"]) * g["ex10"]  # reversal-direction outcome
    def summ(x):
        n = len(x); m = x.mean(); s = x.std()
        return pd.Series({"n": n, "mean": m, "t": m / (s / np.sqrt(n)) if n > 2 and s > 0 else np.nan})
    out["rev_by_regime_10d"] = g.groupby("reg")["dir"].apply(summ).unstack()
    g["zb"] = pd.cut(g["z"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
    out["ex10_by_zbin_all"] = g.groupby("zb", observed=True)["ex10"].apply(summ).unstack()
    ca = g[g.reg == "choppy agitated"]
    out["ex10_by_zbin_choppyag"] = ca.groupby("zb", observed=True)["ex10"].apply(summ).unstack()
    out["ex10_by_zbin_trend"] = g.groupby([g.reg.str.split().str[0], "zb"], observed=True)["ex10"].apply(summ).unstack()
    # 5-day scaled move as situation
    g["z5b"] = pd.cut(g["z5"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
    out["ex10_by_z5bin_by_agit"] = g.groupby([g.reg.str.split().str[1], "z5b"], observed=True)["ex10"].apply(summ).unstack()
    # shorter horizons in choppy agitated, 5d grid
    g5 = df[(df.pos % 5 == 0)].dropna(subset=["z", "f5"]).copy()
    h5 = g5.groupby("coin")["f5"].mean()
    g5["dir5"] = -np.sign(g5["z"]) * (g5["f5"] - g5["coin"].map(h5))
    out["rev5_by_regime"] = g5.groupby("reg")["dir5"].apply(summ).unstack()
    # book side
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].astype(float)
            gain = b["postRebalance_current_allocation"] * (c.shift(-1) / c - 1)
            dd.append(pd.DataFrame({"side": np.sign(b["postRebalance_current_allocation"]), "gain": gain, "win": w, "coin": coin}))
    dd = pd.concat(dd).dropna()
    dd = dd[dd.side != 0]
    out["bar_gain_by_side"] = dd.groupby("side")["gain"].apply(summ).unstack()
    out["bar_gain_by_coin"] = dd.groupby("coin")["gain"].apply(summ).unstack()
    tr = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    out["trades_by_side"] = tr.groupby("side")["net_profit_loss_percent"].agg(["count", "mean", "median"])
    return out

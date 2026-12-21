def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30, min_periods=20).std()
            b["z"] = (c / c.shift(2) - 1) / (sd * np.sqrt(2))
            b["z5"] = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            b["z20"] = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            for h in (1, 3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            tr = b["regime_trend"].astype(str)
            prev = tr.where(tr.isin(["rising", "falling"])).ffill()
            b["prevtrend"] = prev.fillna("none")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["reg"] = tr + " " + b["regime_agitation"].astype(str)
            b["alloc"] = b["postRebalance_current_allocation"]
            b["gain"] = b["alloc"] * b["f1"]
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b[["coin", "win", "pos", "day", "z", "z5", "z20", "f1", "f3", "f5", "f10", "reg", "prevtrend", "alloc", "gain"]])
    df = pd.concat(rows, ignore_index=True)
    out = {}
    def summ(x):
        n = len(x); m = x.mean(); s = x.std()
        return pd.Series({"n": n, "mean": m, "t": m / (s / np.sqrt(n)) if n > 2 and s > 0 else np.nan})
    ca = df[df.reg == "choppy agitated"].copy()
    # book in regime by side and by prior trend
    act = ca[ca.alloc != 0].dropna(subset=["gain"]).copy()
    act["side"] = np.sign(act.alloc)
    out["gain_by_side_prevtrend"] = act.groupby(["prevtrend", "side"])["gain"].apply(summ).unstack()
    out["gain_by_side_win_t"] = act.groupby(["win", "side"])["gain"].sum().unstack()
    # coin raw forward returns in choppy agitated by prior trend, 10d grid, excess over coin holding
    allg = df[df.pos % 10 == 0].dropna(subset=["f10"])
    hold = allg.groupby("coin")["f10"].mean()
    g = ca[ca.pos % 10 == 0].dropna(subset=["f10", "z"]).copy()
    g["ex10"] = g.f10 - g.coin.map(hold)
    out["ex10_by_prevtrend"] = g.groupby("prevtrend")["ex10"].apply(summ).unstack()
    g["zs"] = np.where(g.z > 0, "after rise", "after fall")
    out["ex10_by_prevtrend_zside"] = g.groupby(["prevtrend", "zs"])["ex10"].apply(summ).unstack()
    # 20-day scaled move as situation in choppy agitated (5d grid, 10d fwd excess, all non-overlap 10)
    g["z20b"] = pd.cut(g["z20"], [-np.inf, -1, 0, 1, np.inf])
    out["ex10_by_z20_ca"] = g.groupby("z20b", observed=True)["ex10"].apply(summ).unstack()
    # whole sample 10d grid by z20 and agitation
    a = allg.dropna(subset=["z20"]).copy()
    a["ex10"] = a.f10 - a.coin.map(hold)
    a["ag"] = a.reg.str.split().str[1]
    a["z20b"] = pd.cut(a["z20"], [-np.inf, -1, 0, 1, np.inf])
    out["ex10_by_z20_agit"] = a.groupby(["ag", "z20b"], observed=True)["ex10"].apply(summ).unstack()
    # agitated large 5d rise continuation: by trend
    a["z5b"] = pd.cut(a["z5"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
    out["ex10_z5_agit_by_trend"] = a[a.ag == "agitated"].groupby([a.reg.str.split().str[0], "z5b"], observed=True)["ex10"].apply(summ).unstack()
    out["ex10_z5_agit_by_coin_top"] = a[(a.ag == "agitated") & (a.z5 > 1)].groupby("coin")["ex10"].apply(summ).unstack()
    return out

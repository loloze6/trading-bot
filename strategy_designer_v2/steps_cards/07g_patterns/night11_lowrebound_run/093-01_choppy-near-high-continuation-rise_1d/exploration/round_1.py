def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; out = {}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            hi30 = pd.Series(c).rolling(30, min_periods=30).max().values
            dist = c / hi30 - 1
            dh = df.get("debug_info.components.dist_high.last_history_value")
            ret5b = np.full(n, np.nan); ret5b[5:] = c[5:] / c[:-5] - 1
            ret20b = np.full(n, np.nan); ret20b[20:] = c[20:] / c[:-20] - 1
            dr = np.r_[np.nan, c[1:] / c[:-1] - 1]
            vol20 = pd.Series(dr).rolling(20, min_periods=20).std().values
            wd = pd.to_datetime(df["timestamp"]).dt.weekday.values
            for i in range(0, n - 5, 5):
                rows.append(dict(coin=coin, w=w, i=i, day=str(df["timestamp"].iloc[i])[:10],
                                 fwd=c[i + 5] / c[i] - 1, dist=dist[i],
                                 dh=(dh.iloc[i] if dh is not None else np.nan),
                                 prof=(df["regime"].iloc[i] == "unknown"),
                                 r5=ret5b[i], r20=ret20b[i], vol=vol20[i], wd=wd[i],
                                 fc=df["forecast"].iloc[i], pos=df["postRebalance_current_allocation"].iloc[i]))
    g = pd.DataFrame(rows)
    g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
    g["volr"] = g["vol"] / g.groupby("coin")["vol"].transform("median")
    def tab(sub, col, q=5):
        s = sub.dropna(subset=[col, "ex"]).copy()
        s["b"] = pd.qcut(s[col].rank(method="first"), q, labels=False)
        r = s.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), mean_ex=("ex", "mean"),
                               sd=("ex", "std"), n=("ex", "size"))
        r["t"] = r.mean_ex / (r.sd / np.sqrt(r.n))
        return r.drop(columns="sd").round(4)
    out["n_grid_prof_vs_not"] = g.groupby("prof")["ex"].agg(["mean", "size"])
    out["dist_q_choppy"] = tab(g[g.prof], "dist")
    out["dist_q_notchoppy"] = tab(g[~g.prof], "dist")
    out["r5_q_all"] = tab(g, "r5")
    out["r5_q_choppy"] = tab(g[g.prof], "r5")
    out["r20_q_all"] = tab(g, "r20")
    out["r20_q_choppy"] = tab(g[g.prof], "r20")
    out["vol_q_all"] = tab(g, "volr")
    # daily weekday on coin returns
    dd = []
    for coin, wins in data["days"].items():
        for w, df in wins.items():
            d = df.copy(); d["coin"] = coin; d["w"] = w; dd.append(d)
    D = pd.concat(dd)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    D["cex"] = D["coin_return"] - D.groupby("coin")["coin_return"].transform("mean")
    wdt = D.groupby("wd")["cex"].agg(["mean", "std", "size"])
    wdt["t"] = wdt["mean"] / (wdt["std"] / np.sqrt(wdt["size"]))
    out["weekday_coin_ex"] = wdt.round(5)
    # book by window
    bw = D.groupby("w")["book_return"].agg(["mean", "size"])
    out["book_mean_by_window"] = bw
    # forecast sign vs ex in choppy
    p = g[g.prof].dropna(subset=["fc"])
    p["side"] = np.sign(p["fc"])
    out["choppy_by_fc_sign"] = p.groupby("side")["ex"].agg(["mean", "size"])
    return out

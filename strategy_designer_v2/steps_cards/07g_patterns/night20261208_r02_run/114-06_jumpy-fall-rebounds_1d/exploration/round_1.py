def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 14
    rows = []
    daily = []
    for coin, wins in data["bars"].items():
        g14 = []
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            if n < 60: continue
            lr = np.diff(np.log(c), prepend=np.nan)
            s = pd.Series(lr)
            net28 = pd.Series(np.log(c)).diff(28)
            absum = s.abs().rolling(28).sum()
            er = net28 / absum  # signed efficiency
            vol60 = s.rolling(60, min_periods=20).std()
            # top-3 loss share of fall
            def tls(x):
                net = x.sum()
                if net >= 0: return np.nan
                lo = np.sort(x)[:3]
                return lo.sum() / net
            tl = s.rolling(28).apply(tls, raw=True)
            fwd = np.full(n, np.nan)
            fwd[:n-H] = c[H:] / c[:n-H] - 1
            fwd3 = np.full(n, np.nan); fwd3[:n-3] = c[3:]/c[:n-3]-1
            nxt = np.full(n, np.nan); nxt[:n-1] = c[1:]/c[:n-1]-1
            d = pd.DataFrame({"coin": coin, "w": w, "day": b["timestamp"].astype(str).str[:10],
                              "pos": np.arange(n), "fwd": fwd, "fwd3": fwd3, "nxt": nxt,
                              "er": er, "ret28": np.exp(net28) - 1, "tl": tl,
                              "z1": s / vol60, "vol60": vol60,
                              "fc": b["forecast"].astype(float).values,
                              "alloc": b["postRebalance_current_allocation"].astype(float).values,
                              "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                              "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek.values})
            grid = d[(d.pos % H == 0) & d.fwd.notna()]
            g14.append(grid.fwd)
            rows.append(d)
        if g14:
            m = pd.concat(g14).mean()
            for d in rows:
                if d.coin.iloc[0] == coin and "mu" not in d: d["mu"] = m
    D = pd.concat(rows, ignore_index=True)
    D["ex"] = D.fwd - D.mu
    G = D[(D.pos % H == 0) & D.fwd.notna()].copy()

    def ct(df, col="ex"):
        df = df[df[col].notna()]
        if len(df) < 5: return (len(df), np.nan, np.nan)
        dev = df[col] - df[col].mean()
        sums = dev.groupby(df.day).sum()
        Gn = len(sums)
        se = np.sqrt((sums**2).sum() * Gn/(Gn-1)) / len(df)
        return (len(df), round(df[col].mean()*100, 3), round(df[col].mean()/se, 2))

    def tab(df, key, q=5, col="ex"):
        df = df[df[key].notna()].copy()
        df["q"] = pd.qcut(df[key].rank(method="first"), q, labels=False)
        out = []
        for k, s in df.groupby("q"):
            n, m, t = ct(s, col)
            out.append({"q": k, "lo": round(s[key].min(), 3), "hi": round(s[key].max(), 3), "n": n, "mean%": m, "t": t})
        return pd.DataFrame(out)

    res = {}
    res["signed ER quintiles, ex14"] = tab(G, "er")
    res["ret28 quintiles, ex14"] = tab(G, "ret28")
    up = G[G.ret28 > 0]; dn = G[G.ret28 < 0]
    res["up 28d: ER quintiles"] = tab(up, "er")
    res["down 28d: ER quintiles"] = tab(dn, "er")
    res["down 28d: top-loss share quintiles"] = tab(dn, "tl")
    G["reg"] = G.trend.astype(str) + " " + G.agit.astype(str)
    out = []
    for k, s in G.groupby("reg"):
        n, m, t = ct(s); n2, m2, t2 = ct(s[s.fc > 0])
        out.append({"reg": k, "n": n, "ex%": m, "t": t, "n_fc>0": n2, "ex%fc>0": m2, "t_fc>0": t2})
    res["regime ex14 all and fc>0"] = pd.DataFrame(out)
    # big daily moves -> next 3 days, grid 3
    G3 = D[(D.pos % 3 == 0) & D.fwd3.notna()].copy()
    res["z1 deciles -> fwd3 raw"] = tab(G3, "z1", q=10, col="fwd3")
    # weekday next day
    out = []
    for k, s in D[D.nxt.notna()].groupby("wd"):
        out.append({"wd": k, "n": len(s), "mean%": round(s.nxt.mean()*100, 3), "t": round(stats.ttest_1samp(s.nxt, 0).statistic, 2)})
    res["weekday next-day ret"] = pd.DataFrame(out)
    # vol level
    res["vol60 quintiles ex14"] = tab(G, "vol60")
    return res

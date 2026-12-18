def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            oc = [c for c in b.columns if c.startswith("other_close_")]
            c = b["close"].astype(float)
            O = b[oc].astype(float)
            r1 = c.pct_change()
            or1 = O.pct_change()
            omean1 = or1.mean(axis=1)
            df = pd.DataFrame({"coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                               "pos": np.arange(len(b)), "close": c,
                               "r1": r1, "om1": omean1, "gap1": r1 - omean1,
                               "fc": b["forecast"].astype(float),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for k in (3, 5, 10, 20):
                rk = c.pct_change(k); ork = O.pct_change(k).mean(axis=1)
                df[f"gap{k}"] = rk - ork; df[f"om{k}"] = ork
            for h in (1, 2, 5):
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"of{h}"] = (O.shift(-h) / O - 1).mean(axis=1)
            df["vol20"] = r1.rolling(20).std()
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A["ts"].dt.floor("D")
    out = {}
    def tday(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 10: return (np.nan, len(s), 0)
        d = s.groupby("day")[col].sum()
        m = s[col].mean(); n = len(s); G = len(d)
        dev = s[col] - m
        ds = dev.groupby(s["day"]).sum()
        se = np.sqrt((ds**2).sum() * G / (G - 1)) / n
        return (m, n, m / se)
    # drift per coin, 2-bar and 5-bar grids
    res = {}
    for h in (2, 5):
        g = A[A["pos"] % h == 0].copy()
        g["ex"] = g[f"f{h}"] - g.groupby("coin")[f"f{h}"].transform("mean")
        g["rel"] = g[f"f{h}"] - g[f"of{h}"]  # coin vs others forward
        res[h] = g
    g2 = res[2]
    # 1) 1-day gap deciles x market sign -> forward 2d excess and relative
    g2["gq"] = pd.qcut(g2["gap1"], 5, labels=False)
    g2["mkt_dn"] = (g2["om1"] < 0).astype(int)
    tab = []
    for (q, m), s in g2.groupby(["gq", "mkt_dn"]):
        a = tday(s, "ex"); b_ = tday(s, "rel")
        tab.append({"gap_q": q, "others_down": m, "n": a[1], "ex2": a[0], "t_ex": a[2], "rel2": b_[0], "t_rel": b_[2]})
    out["gap1 quintile x others down, 2d"] = pd.DataFrame(tab)
    # 2) longer gaps -> 5d relative fwd
    g5 = res[5]
    tab = []
    for k in (1, 3, 5, 10, 20):
        s = g5.dropna(subset=[f"gap{k}", "rel"])
        s = s.assign(q=pd.qcut(s[f"gap{k}"], 5, labels=False))
        for q, ss in s.groupby("q"):
            a = tday(ss, "ex"); b_ = tday(ss, "rel")
            tab.append({"k": k, "q": q, "n": a[1], "ex5": a[0], "t_ex": a[2], "rel5": b_[0], "t_rel": b_[2]})
    out["gapk quintile -> 5d"] = pd.DataFrame(tab)
    # 3) by regime: lowest gap1 quintile on down days, 2d ex
    s = g2[(g2["gq"] == 0) & (g2["mkt_dn"] == 1)]
    tab = []
    for (t, a_), ss in s.groupby(["trend", "agit"]):
        a = tday(ss, "ex"); tab.append({"trend": t, "agit": a_, "n": a[1], "ex2": a[0], "t": a[2]})
    out["underrun on down day by regime"] = pd.DataFrame(tab)
    # 4) the whole market's 1-day move -> next 2d of coin (market reversal)
    g2["mq"] = pd.qcut(g2["om1"], 5, labels=False)
    tab = []
    for q, ss in g2.groupby("mq"):
        a = tday(ss, "ex"); tab.append({"mkt_q": q, "n": a[1], "ex2": a[0], "t": a[2], "om1_mean": ss["om1"].mean()})
    out["others 1d move quintile -> coin 2d ex"] = pd.DataFrame(tab)
    # 5) by weekday all bars 1-day forward
    A["ex1"] = A["f1"] - A.groupby("coin")["f1"].transform("mean")
    tab = []
    for wd, ss in A.groupby(A["ts"].dt.weekday):
        a = tday(ss, "ex1"); tab.append({"wd": wd, "n": a[1], "ex1": a[0], "t": a[2]})
    out["weekday 1d"] = pd.DataFrame(tab)
    # 6) book returns by regime
    D = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            pr = b["postRebalance_total_value"].astype(float)
            br = pr.shift(-1) * 0 + b["total_portfolio_value"].astype(float).shift(-1) / pr - 1
            D.append(pd.DataFrame({"trend": b["regime_trend"], "agit": b["regime_agitation"],
                                   "pos": b["postRebalance_current_allocation"].astype(float), "br": br}))
    D = pd.concat(D)
    D = D[D["pos"] != 0]
    out["book bar return in position by regime"] = D.groupby(["trend", "agit"])["br"].agg(["count", "mean"])
    return out

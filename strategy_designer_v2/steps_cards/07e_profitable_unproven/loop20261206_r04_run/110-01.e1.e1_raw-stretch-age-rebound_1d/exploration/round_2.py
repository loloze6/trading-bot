def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d = b.groupby("day").last().reset_index()
            d["nxt"] = d["close"].shift(-1) / d["close"] - 1
            d["pos"] = d["postRebalance_current_allocation"]
            d["inreg"] = (d["regime_trend"] == "falling") & (d["regime_agitation"] == "agitated")
            d["coin"] = c; d["window"] = w
            lr = np.log(d["close"]).diff()
            d["vol20"] = lr.rolling(20, min_periods=15).std()
            d["vol60"] = lr.rolling(60, min_periods=40).std()
            d["volratio"] = d["vol20"] / d["vol60"]
            d["dd60"] = d["close"] / d["close"].rolling(60, min_periods=30).max() - 1
            d["ret10p"] = d["close"] / d["close"].shift(10) - 1
            d["ret30p"] = d["close"] / d["close"].shift(30) - 1
            d["ret60p"] = d["close"] / d["close"].shift(60) - 1
            d["rebound"] = d["close"] / d["low"].rolling(20, min_periods=10).min() - 1
            d["ret5f"] = d["close"].shift(-5) / d["close"] - 1
            d["pos_in_w"] = np.arange(len(d))
            d["age"] = d["inreg"].groupby((~d["inreg"]).cumsum()).cumsum()
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D["inreg"] & D["nxt"].notna()].copy()
    R["gain"] = R["pos"] * R["nxt"]
    allmean = D.groupby("coin")["nxt"].mean()
    # book vs plain long-in-regime
    out["corr pos vs nxt in regime (spearman, p)"] = str(stats.spearmanr(R["pos"], R["nxt"]))
    tR = R.groupby("window").agg(n=("nxt","size"), coin_bps=("nxt", lambda x: x.mean()*1e4),
                                  t=("nxt", lambda x: stats.ttest_1samp(x,0).statistic if len(x)>2 else np.nan))
    out["coin nxt in regime by window"] = tR
    exw17 = R[R["window"]!="w17"]
    out["without w17: book bps / coin bps / n"] = f"{exw17['gain'].mean()*1e4:.1f} / {exw17['nxt'].mean()*1e4:.1f} / {len(exw17)}"
    out["in regime: coin nxt mean bps, t"] = f"{R['nxt'].mean()*1e4:.1f}, {stats.ttest_1samp(R['nxt'],0).statistic:.2f}"
    # all coin-days 1d next return mean vs out of regime
    out["out of regime coin nxt bps"] = float(D[~D["inreg"]]["nxt"].mean()*1e4)
    # grid cases 5d in regime vs features
    G = R[R["pos_in_w"] % 5 == 0].dropna(subset=["ret5f"]).copy()
    gm = D[D["pos_in_w"]%5==0].groupby("coin")["ret5f"].mean()
    G["ex5"] = G["ret5f"] - G["coin"].map(gm)
    res = {}
    for f in ["vol20", "volratio", "dd60", "ret10p", "ret30p", "ret60p", "rebound", "age"]:
        x = G.dropna(subset=[f])
        if len(x) > 20:
            r, p = stats.spearmanr(x[f], x["ex5"])
            q = pd.qcut(x[f].rank(method="first"), 3, labels=False)
            m = x.groupby(q)["ex5"].mean()*100
            res[f] = pd.Series({"n": len(x), "spearman": r, "p": p, "q0%": m.iloc[0], "q1%": m.iloc[1], "q2%": m.iloc[2]})
    out["5d excess vs features (grid, in regime)"] = pd.DataFrame(res).T
    # same on daily (overlap-free 1d) next-day return for more power
    res2 = {}
    for f in ["vol20", "volratio", "dd60", "ret10p", "ret30p", "ret60p", "rebound", "age"]:
        x = R.dropna(subset=[f])
        r, p = stats.spearmanr(x[f], x["nxt"])
        q = pd.qcut(x[f].rank(method="first"), 3, labels=False)
        m = x.groupby(q)["nxt"].mean()*1e4
        res2[f] = pd.Series({"n": len(x), "spearman": r, "p": p, "q0bps": m.iloc[0], "q1bps": m.iloc[1], "q2bps": m.iloc[2]})
    out["1d next ret vs features (in regime)"] = pd.DataFrame(res2).T
    return out

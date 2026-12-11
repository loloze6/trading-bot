def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [5, 10, 20]
    coin_mean = {}
    for coin, wins in data["bars"].items():
        for h in H + [15]:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            coin_mean[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    allrc = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            vol30 = r1.rolling(30, min_periods=20).std()
            hi20 = c.rolling(20, min_periods=15).max()
            slip = (c / hi20 - 1) / vol30
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            fc = b["forecast"]
            al = b["postRebalance_current_allocation"]
            wn = int(str(w)[1:])
            allrc.append(pd.DataFrame({"slip": slip[rc], "fc": fc[rc], "al": al[rc]}))
            for h in H:
                for i in range(0, len(c) - h, h):
                    if not rc.iloc[i] or pd.isna(slip.iloc[i]):
                        continue
                    d = dict(h=h, coin=coin, wn=wn, day=ts.iloc[i].normalize(), slip=slip.iloc[i],
                             fc=fc.iloc[i], yr=ts.iloc[i].year,
                             ex=c.iloc[i + h] / c.iloc[i] - 1 - coin_mean[(coin, h)])
                    if h == 20:
                        d["ex05"] = c.iloc[i + 5] / c.iloc[i] - 1 - coin_mean[(coin, 5)]
                        d["ex520"] = c.iloc[i + 20] / c.iloc[i + 5] - 1 - coin_mean[(coin, 15)]
                    rows.append(d)
    df = pd.DataFrame(rows)
    A = pd.concat(allrc).dropna()
    A["sq"] = pd.qcut(A["slip"], 5, labels=False, duplicates="drop")
    out["forecast_vs_rawslip_quintile"] = A.groupby("sq").agg(slip=("slip", "mean"), fc=("fc", "mean"),
                                                              fc_zero_share=("fc", lambda x: (x == 0).mean()),
                                                              alloc=("al", "mean"), n=("slip", "size"))
    out["spearman_fc_slip_all_rc_bars"] = round(stats.spearmanr(A["slip"], A["fc"])[0], 3)

    def clus_slope(sub, y):
        sub = sub.dropna(subset=["slip", y])
        x = sub["slip"].values; yy = sub[y].values
        X = np.column_stack([np.ones(len(x)), x])
        beta = np.linalg.lstsq(X, yy, rcond=None)[0]
        e = yy - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for dday, idx in sub.groupby("day").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        G = sub["day"].nunique(); n = len(sub)
        V = XtXi @ meat @ XtXi * G / (G - 1) * (n - 1) / (n - 2)
        return pd.Series({"slope%perunit": 100 * beta[1], "t": beta[1] / np.sqrt(V[1, 1]), "n": n, "days": G})

    res = {}
    for h in H:
        s = df[df.h == h]
        res[f"h{h}_all"] = clus_slope(s, "ex")
        res[f"h{h}_w1-9"] = clus_slope(s[s.wn <= 9], "ex")
        res[f"h{h}_w10-18"] = clus_slope(s[s.wn >= 10], "ex")
        res[f"h{h}_exBTC_ETH"] = clus_slope(s[~s.coin.isin(["BTCUSD", "ETHUSD"])], "ex")
    s20 = df[df.h == 20]
    res["h20_days0-5"] = clus_slope(s20, "ex05")
    res["h20_days5-20"] = clus_slope(s20, "ex520")
    out["slope_ex_on_rawslip"] = pd.DataFrame(res).T.round(3)
    s10 = df[df.h == 10].copy()
    s10["q"] = pd.qcut(s10["slip"], 3, labels=["deep", "mid", "near_high"])
    out["h10_tercile_by_half"] = s10.groupby([s10.wn >= 10, "q"])["ex"].agg(["mean", "count"]).round(4)
    out["h10_tercile_slip_bounds"] = s10.groupby("q")["slip"].agg(["min", "max"]).round(2)
    return out

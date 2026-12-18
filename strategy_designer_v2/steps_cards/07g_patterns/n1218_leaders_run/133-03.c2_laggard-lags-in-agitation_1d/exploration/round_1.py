def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = 5
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            oc = [c for c in b.columns if c.startswith("other_close_")]
            closes = pd.concat([b["close"]] + [b[c] for c in oc], axis=1).astype(float)
            lr5 = np.log(closes / closes.shift(H))
            own = lr5.iloc[:, 0]
            oth = lr5.iloc[:, 1:]
            def lead(row, top=True):
                r = row.dropna().sort_values(ascending=not top)
                if len(r) < 2: return np.nan
                k = int(np.ceil(len(r) / 3))
                return r.iloc[:k].mean()
            up = oth.apply(lambda r: lead(r, True), axis=1)
            dn = oth.apply(lambda r: lead(r, False), axis=1)
            mkt5 = lr5.mean(axis=1)
            fwd = closes.shift(-H) / closes - 1
            fown = fwd.iloc[:, 0]
            fmkt = fwd.mean(axis=1)
            vol = np.log(b["close"]).diff().rolling(30).std()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                               "gap_up": up - own, "gap_dn": own - dn, "own5": own, "mkt5": mkt5,
                               "upmove": up, "dnmove": dn,
                               "fown": fown, "frel": fown - fmkt, "fmkt": fmkt,
                               "agit": b["regime_agitation"], "trend": b["regime_trend"],
                               "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                               "vol": vol, "wd": ts.dt.weekday, "year": ts.dt.year})
            rows.append(df)
    d = pd.concat(rows)
    g = d[(d.pos % H == 0)].dropna(subset=["frel", "gap_up", "gap_dn"])
    out = {}
    out["n_grid"] = len(g)
    # z of gap_up within coin
    g = g.copy()
    def tt(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean_%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    g["q_gapup"] = g.groupby(["coin"])["gap_up"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["frel by gap_up quintile, all"] = g.groupby("q_gapup")["frel"].apply(tt).unstack()
    out["frel by gap_up quintile x agit"] = g.groupby(["agit", "q_gapup"])["frel"].apply(tt).unstack()
    g["q_gapdn"] = g.groupby(["coin"])["gap_dn"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["frel by gap_dn quintile x agit"] = g.groupby(["agit", "q_gapdn"])["frel"].apply(tt).unstack()
    # own 5d relative move (coin minus market) -> next relative
    g["rel5"] = g["own5"] - g["mkt5"]
    g["q_rel5"] = g.groupby("coin")["rel5"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["frel by own rel5 quintile x trend"] = g.groupby(["trend", "q_rel5"])["frel"].apply(tt).unstack()
    out["fown by own rel5 quintile x agit"] = g.groupby(["agit", "q_rel5"])["fown"].apply(tt).unstack()
    # correlation of rel5 with frel by regime
    out["spearman rel5 vs frel by regime"] = g.groupby(["trend", "agit"]).apply(lambda x: pd.Series({"n": len(x), "rho": stats.spearmanr(x.rel5, x.frel)[0], "p": stats.spearmanr(x.rel5, x.frel)[1]}))
    # market's leaders move -> coin's own forward
    g["q_up"] = pd.qcut(g["upmove"], 5, labels=False, duplicates="drop")
    out["fown by leaders up move quintile x agit"] = g.groupby(["agit", "q_up"])["fown"].apply(tt).unstack()
    # positions
    act = d[d.fc != 0]
    out["active bars, by year"] = act.groupby("year").size()
    out["positions active, frel by agit/trend"] = act[act.pos % H == 0].groupby("trend")["frel"].apply(tt).unstack()
    # weekday on all bars daily coin return
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c / c.shift(1))
            oth = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in b.columns:
                    oc = pd.to_numeric(b[col], errors="coerce")
                    oth.append(np.log(oc / oc.shift(1)))
            O = pd.concat(oth, axis=1)
            nO = O.notna().sum(axis=1)
            allm = (O.sum(axis=1, skipna=True) + lr) / (nO + 1)
            omean = O.mean(axis=1)
            rel = lr - allm
            vol20 = lr.rolling(20).std()
            mvol20 = allm.rolling(20).std()
            fwd = c.shift(-3) / c - 1
            fwd1 = c.shift(-1) / c - 1
            fwd6 = c.shift(-6) / c - 1
            idx = np.arange(len(b))
            d = pd.DataFrame({"coin": coin, "w": w, "pos": idx, "lr": lr, "mkt": allm, "omean": omean, "rel": rel,
                              "fwd": fwd, "fwd1": fwd1, "fwd6": fwd6, "vol20": vol20, "mvol20": mvol20,
                              "agit": b["regime_agitation"], "trend": b["regime_trend"],
                              "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby("coin")["fwd"].apply(lambda s: s[D.loc[s.index, "pos"] % 3 == 0].mean())
    D["ex"] = D["fwd"] - D["coin"].map(drift)
    G = D[(D["pos"] % 3 == 0) & D["ex"].notna() & D["mkt"].notna()].copy()

    def summ(g, col="ex"):
        x = g[col].dropna()
        g = g.loc[x.index]
        bd = g.groupby("day")[col].sum(); cnt = g.groupby("day")[col].count()
        m = x.mean()
        se = np.sqrt((bd - cnt * m).pow(2).sum()) / len(x) if len(x) > 1 else np.nan
        return pd.Series({"n": len(x), "days": len(bd), "mean%": 100 * m, "t_day": m / se if se else np.nan})

    def slope_t(g, xcol, ycol="ex"):
        g = g[[xcol, ycol, "day"]].dropna()
        if len(g) < 10: return pd.Series({"n": len(g)})
        X = g[xcol] - g[xcol].mean(); y = g[ycol]
        b = (X * y).sum() / (X ** 2).sum()
        e = y - y.mean() - b * X
        bd = (X * e).groupby(g["day"]).sum()
        se = np.sqrt((bd ** 2).sum()) / (X ** 2).sum()
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "slope": b, "t_day": b / se})

    out = {}
    # market fall graded: all coins, by regime
    G["mktz"] = G["mkt"] / G["mvol20"]
    G["fall"] = -G["mkt"]
    out["slope ex on market fall, by agitation"] = G.groupby("agit").apply(lambda g: slope_t(g, "fall"))
    out["slope ex on market fall, by trend (agitated)"] = G[G.agit == "agitated"].groupby("trend").apply(lambda g: slope_t(g, "fall"))
    out["slope ex on mkt z-fall, by agitation"] = G.assign(fz=-G["mktz"]).groupby("agit").apply(lambda g: slope_t(g, "fz"))
    # crash bins within agitated
    A = G[G.agit == "agitated"].copy()
    A["mbin"] = pd.cut(A["mkt"], [-1, -0.08, -0.05, -0.03, -0.01, 0.01, 0.03, 0.05, 1])
    out["agitated by market move bin"] = A.groupby("mbin").apply(summ)
    A["mbin1"] = A["mbin"]
    out["agitated by market bin, next 1d"] = A.assign(ex1=A["fwd1"]).groupby("mbin").apply(lambda g: summ(g, "ex1"))
    # within crash days (mkt<=-0.03), slope on rel (lag)
    C = G[G["mkt"] <= -0.03].copy()
    C["lagv"] = -C["rel"]
    out["crash<=-3%: slope ex on lag, by agit"] = C.groupby("agit").apply(lambda g: slope_t(g, "lagv"))
    out["crash<=-3%: slope ex on fall, by agit"] = C.groupby("agit").apply(lambda g: slope_t(g, "fall"))
    # own coin fall vs market fall: which carries the rebound in agitated
    A["ownfall"] = -A["lr"]
    out["agitated: slope ex on own fall"] = slope_t(A, "ownfall")
    out["agitated: slope ex on lag (-rel)"] = slope_t(A.assign(lagv=-A["rel"]), "lagv")
    # coin volatility level
    G["vq"] = G.groupby("coin")["vol20"].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
    out["by coin vol20 quartile"] = G.groupby("vq").apply(summ)
    out["calm: market quintile split"] = G[G.agit == "calm"].assign(mq=pd.qcut(G.loc[G.agit=="calm","mkt"],5,labels=False)).groupby("mq").apply(summ)
    # book worst/best days context
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            dd.append(t.assign(coin=coin, w=w))
    DD = pd.concat(dd)
    bk = DD.groupby(["w", "day"])["book_return"].mean().dropna()
    cr = DD.groupby(["w", "day"])["coin_return"].mean().reindex(bk.index)
    q = bk.rank(pct=True)
    out["book top/bottom 2% days: coin mean ret%"] = pd.Series({
        "top_n": (q > 0.98).sum(), "top_coin%": 100 * cr[q > 0.98].mean(), "top_book%": 100 * bk[q > 0.98].mean(),
        "bot_n": (q < 0.02).sum(), "bot_coin%": 100 * cr[q < 0.02].mean(), "bot_book%": 100 * bk[q < 0.02].mean()})
    return out

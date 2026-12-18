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
            O = pd.concat(oth, axis=1) if oth else pd.DataFrame(index=b.index)
            omean = O.mean(axis=1, skipna=True)
            nO = O.notna().sum(axis=1)
            allm = (O.sum(axis=1, skipna=True) + lr) / (nO + 1)
            rel = lr - allm
            lr3 = np.log(c / c.shift(3))
            O3 = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in b.columns:
                    oc = pd.to_numeric(b[col], errors="coerce")
                    O3.append(np.log(oc / oc.shift(3)))
            m3 = pd.concat(O3, axis=1).mean(axis=1) if O3 else lr3 * np.nan
            rel3 = lr3 - (m3 * nO + lr3) / (nO + 1)
            vol20 = lr.rolling(20).std()
            fwd = c.shift(-3) / c - 1
            fwd1 = c.shift(-1) / c - 1
            idx = np.arange(len(b))
            d = pd.DataFrame({"coin": coin, "w": w, "pos": idx, "lr": lr, "mkt": allm, "rel": rel,
                              "rel3": rel3, "mkt3": m3, "fwd": fwd, "fwd1": fwd1, "vol20": vol20,
                              "agit": b["regime_agitation"], "trend": b["regime_trend"],
                              "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby("coin")["fwd"].apply(lambda s: s[D.loc[s.index, "pos"] % 3 == 0].mean())
    D["ex"] = D["fwd"] - D["coin"].map(drift)
    G = D[(D["pos"] % 3 == 0) & D["ex"].notna() & D["mkt"].notna()].copy()

    def summ(g):
        x = g["ex"]
        bd = g.groupby("day")["ex"].sum()
        n_days = len(bd)
        m = x.mean()
        se = np.sqrt((bd - g.groupby("day")["ex"].count() * m).pow(2).sum()) / len(x) if len(x) > 1 else np.nan
        return pd.Series({"n": len(x), "days": n_days, "mean%": 100 * m, "t_day": m / se if se else np.nan})

    out = {}
    G["mq"] = pd.qcut(G["mkt"], 5, labels=False)
    G["rq"] = pd.qcut(G["rel"], 5, labels=False)
    G["r3q"] = pd.qcut(G["rel3"], 5, labels=False)
    out["by market 1d move quintile"] = G.groupby("mq").apply(summ)
    out["by rel 1d quintile"] = G.groupby("rq").apply(summ)
    out["by rel 3d quintile"] = G.groupby("r3q").apply(summ)
    out["agit x rel 1d quintile"] = G.groupby(["agit", "rq"]).apply(summ)
    out["agit x market quintile"] = G.groupby(["agit", "mq"]).apply(summ)
    out["trend x rel3 quintile"] = G.groupby(["trend", "r3q"]).apply(summ)
    crash = G[G["mkt"] <= -0.05]
    crash = crash.assign(lagside=np.where(crash["rel"] < 0, "lag", "lead"))
    out["crash days: lag vs lead x agit"] = crash.groupby(["agit", "lagside"]).apply(summ)
    rally = G[G["mkt"] >= 0.05]
    rally = rally.assign(side=np.where(rally["rel"] > 0, "lead", "lag"))
    out["rally days: lead vs lag x agit"] = rally.groupby(["agit", "side"]).apply(summ)
    out["by weekday"] = G.groupby("wd").apply(summ)
    out["by window"] = G.groupby("w").apply(summ)
    # book daily
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            dd.append(t.assign(coin=coin, w=w))
    DD = pd.concat(dd)
    bk = DD.groupby(["w", "day"])["book_return"].mean().dropna()
    out["book daily mean bps, sd, n"] = pd.Series({"mean_bps": 1e4 * bk.mean(), "sd%": 100 * bk.std(), "n": len(bk)})
    out["book by window mean bps"] = bk.groupby(level=0).agg(["mean", "count"]).assign(mean=lambda x: 1e4 * x["mean"])
    return out

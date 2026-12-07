import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in [5, 10]}
        for w, b in wins.items():
            c = b["close"].reset_index(drop=True)
            for h in [5, 10]:
                idx = np.arange(0, len(c), h)
                f = (c.shift(-h) / c - 1).iloc[idx].dropna()
                allr[h].append(f)
        mu = {h: pd.concat(allr[h]).mean() for h in [5, 10]}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            lr = np.log(c).diff()
            d = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(len(b)),
                              "fc": b["forecast"].fillna(0),
                              "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                              "ts": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in [5, 10]:
                d[f"x{h}"] = c.shift(-h) / c - 1 - mu[h]
            d["ret20"] = c / c.shift(20) - 1
            d["ret5"] = c / c.shift(5) - 1
            d["vol20"] = lr.rolling(20).std() * np.sqrt(20)
            d["smooth"] = np.log(c / c.shift(20)) / d["vol20"]
            d["up20"] = (lr > 0).rolling(20).mean()
            d["dist_hi"] = c / c.rolling(60).max() - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    res = []
    for h in [5, 10]:
        G = D[(D.i % h == 0) & D.rc & D[f"x{h}"].notna()].copy()
        a = G[G.fc > 0][f"x{h}"]; z = G[G.fc == 0][f"x{h}"]
        res.append({"h": h, "n_pos": len(a), "n_zero": len(z), "excess_pos%": a.mean()*100,
                    "excess_zero%": z.mean()*100, "welch_t": stats.ttest_ind(a, z, equal_var=False).statistic,
                    "t_pos_one": stats.ttest_1samp(G[G.fc > 0].groupby("ts")[f"x{h}"].sum(), 0).statistic,
                    "days_pos": G[G.fc > 0].ts.nunique()})
    out["fc>0 vs fc=0, excess vs coin mean"] = pd.DataFrame(res)
    G = D[(D.i % 5 == 0) & D.rc & D.x5.notna() & D.smooth.notna()].copy()
    G["pos"] = G.fc > 0
    out["by coin 5d excess% (fc>0, fc=0)"] = G.groupby(["coin", "pos"]).x5.agg(["size", "mean"]).assign(mean=lambda x: x["mean"]*100).unstack()
    out["by year 5d excess% fc>0"] = G[G.pos].assign(y=G.ts.dt.year).groupby("y").x5.agg(["size", "mean"]).assign(mean=lambda x: x["mean"]*100)
    # standardized predictors, multivariate OLS
    regs = {}
    for h in [5, 10]:
        H = D[(D.i % h == 0) & D.rc & D[f"x{h}"].notna() & D.smooth.notna() & D.dist_hi.notna()].copy()
        for v in ["ret20", "smooth", "up20", "vol20", "dist_hi", "ret5"]:
            H[v + "_z"] = (H[v] - H[v].mean()) / H[v].std()
        for name, cols in {"ret20": ["ret20_z"], "smooth": ["smooth_z"], "up20": ["up20_z"],
                           "ret20+up20": ["ret20_z", "up20_z"], "ret20+smooth": ["ret20_z", "smooth_z"],
                           "ret20+vol20": ["ret20_z", "vol20_z"], "dist_hi": ["dist_hi_z"],
                           "ret20+dist_hi": ["ret20_z", "dist_hi_z"]}.items():
            X = np.column_stack([np.ones(len(H))] + [H[c].values for c in cols])
            y = H[f"x{h}"].values
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            e = y - X @ beta
            XtXi = np.linalg.inv(X.T @ X)
            S = pd.DataFrame(X * e[:, None]).groupby(H.ts.values).sum().values
            V = XtXi @ (S.T @ S) @ XtXi
            for j, c in enumerate(cols):
                regs[f"h{h} {name}: {c}"] = pd.Series({"coef%": beta[j+1]*100, "t_clust": beta[j+1]/np.sqrt(V[j+1, j+1]), "n": len(H)})
    out["regressions"] = pd.DataFrame(regs).T
    # up20 within ret20 terciles
    G["rt"] = pd.qcut(G.ret20.rank(method="first"), 3, labels=False)
    G["ut"] = G.groupby("rt").up20.transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["5d excess% ret20 tercile x up20 tercile"] = (G.groupby(["rt", "ut"]).x5.mean()*100).unstack()
    G["st"] = G.groupby("rt").smooth.transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["5d excess% ret20 tercile x smooth tercile"] = (G.groupby(["rt", "st"]).x5.mean()*100).unstack()
    out["5d excess% by ret20 quintile, ex BTC ETH"] = G[~G.coin.isin(["BTCUSD", "ETHUSD"])].assign(
        q=lambda x: pd.qcut(x.ret20.rank(method="first"), 5, labels=False)).groupby("q").x5.agg(["size", "mean"]).assign(mean=lambda x: x["mean"]*100)
    return out

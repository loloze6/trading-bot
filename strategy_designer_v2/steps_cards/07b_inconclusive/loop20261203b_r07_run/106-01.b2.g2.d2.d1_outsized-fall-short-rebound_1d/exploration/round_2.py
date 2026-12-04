def explore(data):
    import numpy as np, pandas as pd
    out = {}
    def slope_t(x, y, g):
        x = np.asarray(x, float); y = np.asarray(y, float)
        X = np.column_stack([np.ones_like(x), x])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        G = pd.Series(range(len(g))).groupby(np.asarray(g)).apply(list)
        meat = np.zeros((2, 2))
        for ix in G:
            s = (X[ix] * e[ix, None]).sum(0); meat += np.outer(s, s)
        n = len(G)
        V = XtXi @ meat @ XtXi * n / (n - 1)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), len(x), n
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            fc = b["forecast"].astype(float).fillna(0.0)
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            al = b["postRebalance_current_allocation"].astype(float).fillna(0)
            for h in [1, 2, 3, 5, 7]:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    cell = range(i, min(i + h, len(b)))
                    cand = [j for j in cell if reg.iloc[j] and fc.iloc[j] >= 2 and pd.notna(fwd.iloc[j])]
                    if cand:
                        j = cand[0]
                        rows.append(dict(coin=coin, w=w, h=h, ts=b["timestamp"].iloc[j], fc=fc.iloc[j],
                                         fwd=fwd.iloc[j], kind="sig"))
                    if pd.notna(fwd.iloc[i]):
                        rows.append(dict(coin=coin, w=w, h=h, ts=b["timestamp"].iloc[i], fc=np.nan,
                                         fwd=fwd.iloc[i], kind="grid"))
    d = pd.DataFrame(rows)
    drift = d[d.kind == "grid"].groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(drift, on=["coin", "h"])
    d["un"] = d.fwd - d.drift
    s = d[d.kind == "sig"]
    res = []
    for h, g in s.groupby("h"):
        b_, t_, n_, nd = slope_t(g.fc, g.un, g.ts)
        res.append(dict(h=h, cases=n_, days=nd, slope=b_, t=t_, mean_un=g.un.mean(),
                        mean_total=g.fwd.mean(), t_mean=g.un.mean() / (g.un.std() / np.sqrt(len(g)))))
    out["signals_by_horizon"] = pd.DataFrame(res)
    g3 = s[s.h == 3].copy()
    g3["q"] = pd.qcut(g3.fc.rank(method="first"), 3, labels=["low", "mid", "high"])
    out["h3_fc_tercile"] = g3.groupby("q", observed=True).agg(n=("un", "size"), mean_un=("un", "mean"),
                                                             mean_fc=("fc", "mean"))
    out["h3_by_window"] = g3.groupby("w").agg(n=("un", "size"), mean_un=("un", "mean"))
    out["h3_by_coin"] = g3.groupby("coin").agg(n=("un", "size"), mean_un=("un", "mean"),
                                               corr=("un", lambda x: np.corrcoef(g3.loc[x.index, "fc"], x)[0, 1] if len(x) > 3 else np.nan))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in range(1, 12) if f"other_close_{k}" in b.columns]
            r3 = c / c.shift(3) - 1
            ups = []; valid = []
            for k in oc:
                o = b[f"other_close_{k}"].astype(float)
                orr = o / o.shift(3) - 1
                ups.append((orr > 0).astype(float).where(orr.notna()))
            U = pd.concat(ups, axis=1)
            share = U.mean(axis=1)
            nvalid = U.notna().sum(axis=1)
            # mean other-coin 3d return
            ors = pd.concat([b[f"other_close_{k}"].astype(float) / b[f"other_close_{k}"].astype(float).shift(3) - 1 for k in oc], axis=1).mean(axis=1)
            f5 = c.shift(-5) / c - 1
            f1 = c.shift(-1) / c - 1
            vol = np.log(c).diff().rolling(30).std()
            idx = np.arange(0, len(b), 5)
            for i in idx:
                rows.append(dict(coin=coin, w=w, r3=r3.iloc[i], share=share.iloc[i], nv=nvalid.iloc[i],
                                 ors=ors.iloc[i], f5=f5.iloc[i], vol=vol.iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 wd=pd.Timestamp(b["timestamp"].iloc[i]).weekday(), alloc=b["postRebalance_current_allocation"].iloc[i]))
    d = pd.DataFrame(rows).dropna(subset=["r3", "share", "f5"])
    d = d[d.nv >= 2]
    drift = d.groupby("coin")["f5"].mean()
    sd = d.groupby("coin")["f5"].std()
    d["u5"] = d["f5"] - d["coin"].map(drift)
    d["z5"] = d["u5"] / d["coin"].map(sd)
    d["rz3"] = d["r3"] / (d["vol"] * np.sqrt(3))
    d["sig"] = np.sign(d["r3"])
    d["u5s"] = d["u5"] * d["sig"]  # continuation in direction of own move
    d["broad"] = np.where(d.sig > 0, d.share, 1 - d.share)  # share moving with coin
    d["bq"] = pd.cut(d["broad"], [-0.01, 0.25, 0.5, 0.75, 1.01], labels=["<=25", "25-50", "50-75", ">75"])
    def agg(g):
        return pd.Series(dict(n=len(g), mean_cont=g.u5s.mean(), t=g.u5s.mean() / (g.u5s.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan, z=g.z5.mul(g.sig).mean()))
    out = {}
    out["all by breadth bucket"] = d.groupby("bq").apply(agg)
    out["by sign and breadth"] = d.groupby(["sig", "bq"]).apply(agg)
    out["by trend and breadth"] = d.groupby(["trend", "bq"]).apply(agg)
    out["by agit and breadth"] = d.groupby(["agit", "bq"]).apply(agg)
    # strong own moves only
    s = d[d.rz3.abs() > d.rz3.abs().median()]
    out["strong moves: trend x breadth"] = s.groupby(["trend", "bq"]).apply(agg)
    # regression of u5 on idiosyncratic and market 3d moves
    d["idio"] = d["r3"] - d["ors"]
    res = {}
    for tr, g in list(d.groupby("trend")) + [("all", d)]:
        g = g.dropna(subset=["idio", "ors", "u5"])
        X = np.column_stack([np.ones(len(g)), g.idio, g.ors])
        beta, *_ = np.linalg.lstsq(X, g.u5, rcond=None)
        e = g.u5 - X @ beta
        cov = np.linalg.inv(X.T @ X) * (e.var(ddof=3))
        se = np.sqrt(np.diag(cov))
        res[tr] = dict(n=len(g), b_idio=beta[1], t_idio=beta[1] / se[1], b_mkt=beta[2], t_mkt=beta[2] / se[2])
    out["u5 ~ idio3 + mkt3 by trend"] = pd.DataFrame(res).T
    out["market mean 3d (ors) quintile -> u5 (not signed)"] = d.groupby(pd.qcut(d.ors, 5)).u5.agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    out["n by coin"] = d.groupby("coin").size()
    return out

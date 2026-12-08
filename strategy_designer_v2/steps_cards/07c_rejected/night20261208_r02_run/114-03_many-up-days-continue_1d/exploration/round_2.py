def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            n = len(c)
            lr = np.log(c).diff()
            ret28 = c / c.shift(28) - 1
            absum = lr.abs().rolling(28).sum()
            eff = np.log(c / c.shift(28)) / absum
            smooth = eff.abs()
            maxday = lr.abs().rolling(28).max()
            jump = maxday / absum
            ret14 = c / c.shift(14) - 1
            abs14 = lr.abs().rolling(14).sum()
            eff14 = np.log(c / c.shift(14)) / abs14
            for h in (7, 14, 28):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if pd.isna(fwd.iloc[i]) or pd.isna(ret28.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, ret28=ret28.iloc[i], eff=eff.iloc[i],
                                     smooth=smooth.iloc[i], jump=jump.iloc[i], eff14=eff14.iloc[i],
                                     fwd=fwd.iloc[i], trend=b["regime_trend"].iloc[i],
                                     agit=b["regime_agitation"].iloc[i],
                                     day=pd.Timestamp(b["timestamp"].iloc[i]).normalize(),
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    d["ex"] = d["fwd"] - d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["sgn"] = np.sign(d.ret28)
    def ols(sub, xs):
        s = sub[xs + ["ex", "day"]].dropna()
        if len(s) < 25: return pd.Series({"n": len(s)})
        X = np.column_stack([np.ones(len(s))] + [s[x].values for x in xs]); y = s["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        # day-clustered SE
        g = pd.DataFrame(X * e[:, None]).groupby(s["day"].values).sum().values
        V = XtXi @ (g.T @ g) @ XtXi
        res = {"n": len(s), "days": s["day"].nunique()}
        for k, x in enumerate(xs):
            res[x + "_b"] = beta[k + 1]; res[x + "_t"] = beta[k + 1] / np.sqrt(V[k + 1, k + 1])
        return pd.Series(res)
    out = {}
    tab = {}
    for h in (7, 14, 28):
        dh = d[d.h == h]
        tab[f"h{h} all eff"] = ols(dh, ["eff"])
        tab[f"h{h} all ret28+eff"] = ols(dh, ["ret28", "eff"])
        tab[f"h{h} neg eff"] = ols(dh[dh.sgn < 0], ["eff"])
        tab[f"h{h} neg ret28+eff"] = ols(dh[dh.sgn < 0], ["ret28", "eff"])
        tab[f"h{h} pos ret28+eff"] = ols(dh[dh.sgn > 0], ["ret28", "eff"])
        tab[f"h{h} all eff14"] = ols(dh, ["eff14"])
    out["clustered"] = pd.DataFrame(tab).T
    d14 = d[d.h == 14].copy()
    d14["et"] = pd.qcut(d14.eff.rank(method="first"), 5, labels=False)
    out["14d_eff_quintile"] = d14.groupby("et").agg(eff=("eff", "mean"), ret28=("ret28", "mean"),
                                                  ex=("ex", "mean"), n=("ex", "size"),
                                                  tstat=("ex", lambda s: s.mean() / s.std() * np.sqrt(len(s))))
    d14["half"] = np.where(d14.year <= 2019, "to2019", "2020on")
    out["14d_eff_by_half"] = d14.groupby("half").apply(lambda g: ols(g, ["eff"]))
    out["14d_eff_by_trend"] = d14.groupby("trend").apply(lambda g: ols(g, ["eff"]))
    out["14d_eff_by_agit"] = d14.groupby("agit").apply(lambda g: ols(g, ["eff"]))
    out["14d_eff_by_coin"] = d14.groupby("coin").apply(lambda g: ols(g, ["eff"]))
    neg = d14[d14.sgn < 0]
    out["14d_neg_eff_by_agit"] = neg.groupby("agit").apply(lambda g: ols(g, ["eff"]))
    out["14d_neg_eff_by_trend"] = neg.groupby("trend").apply(lambda g: ols(g, ["eff"]))
    return out

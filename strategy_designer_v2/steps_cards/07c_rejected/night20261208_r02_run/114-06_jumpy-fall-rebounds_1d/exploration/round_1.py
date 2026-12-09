def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hold = {}
    for coin, wins in bars.items():
        # holding means per horizon over all windows (grid)
        for h in (7, 14, 28):
            rr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            hold[(coin, h)] = np.mean(rr) if rr else np.nan
        for w, df in wins.items():
            c = df["close"].values.astype(float)
            ts = pd.to_datetime(df["timestamp"]).dt.floor("D").values
            r = np.r_[np.nan, c[1:] / c[:-1] - 1]
            tr = df["regime_trend"].values
            ag = df["regime_agitation"].values
            fc = df["forecast"].values
            n = len(c)
            for t in range(0, n, 14):
                if t < 28:
                    continue
                win = r[t - 27:t + 1]
                if np.isnan(win).any():
                    continue
                net = c[t] / c[t - 28] - 1
                lr = np.log1p(win)
                netl = lr.sum()
                absum = np.abs(lr).sum()
                eff = netl / absum if absum > 0 else 0  # signed efficiency
                # jump share: share of net from top-3 same-direction days
                if netl < 0:
                    top = np.sort(lr)[:3].sum()
                else:
                    top = np.sort(lr)[-3:].sum()
                share = top / netl if netl != 0 else np.nan
                d = {"coin": coin, "w": w, "day": ts[t], "ret28": net, "eff": eff,
                     "share": share, "trend": tr[t], "agit": ag[t], "fc": fc[t]}
                for h in (7, 14, 28):
                    if t + h < n:
                        d[f"f{h}"] = c[t + h] / c[t] - 1 - hold[(coin, h)]
                        d[f"raw{h}"] = c[t + h] / c[t] - 1
                    else:
                        d[f"f{h}"] = np.nan
                        d[f"raw{h}"] = np.nan
                rows.append(d)
    D = pd.DataFrame(rows)

    def summ(g, col="f14"):
        g = g.dropna(subset=[col])
        if len(g) < 5:
            return pd.Series({"n": len(g)})
        ds = g.groupby("day")[col].apply(lambda x: (x - g[col].mean()).sum())
        G = len(ds)
        se = np.sqrt((ds ** 2).sum() * G / max(G - 1, 1)) / len(g)
        return pd.Series({"n": len(g), "days": G, "mean": g[col].mean(),
                          "t": g[col].mean() / se if se > 0 else np.nan})

    out = {}
    D["dir"] = np.where(D.ret28 < 0, "down", "up")
    dn = D[D.ret28 < 0].copy()
    up = D[D.ret28 >= 0].copy()
    dn["shq"] = pd.qcut(dn.share.rank(method="first"), 4, labels=["q1low", "q2", "q3", "q4high"])
    up["shq"] = pd.qcut(up.share.rank(method="first"), 4, labels=["q1low", "q2", "q3", "q4high"])
    for h in (7, 14, 28):
        out[f"down: fwd{h} excess by top3 share quartile"] = dn.groupby("shq").apply(lambda g: summ(g, f"f{h}"))
    out["up: fwd14 excess by top3 share quartile"] = up.groupby("shq").apply(summ)
    # smoothness (efficiency) as continuation
    D["effq"] = pd.qcut(D.eff.rank(method="first"), 6, labels=[f"e{i}" for i in range(1, 7)])
    out["all: fwd14 by signed efficiency sextile (e1 smooth down, e6 smooth up)"] = D.groupby("effq").apply(summ)
    out["all: fwd28 by signed efficiency sextile"] = D.groupby("effq").apply(lambda g: summ(g, "f28"))
    D["rq"] = pd.qcut(D.ret28.rank(method="first"), 6, labels=[f"r{i}" for i in range(1, 7)])
    out["all: fwd14 by 28d return sextile"] = D.groupby("rq").apply(summ)
    dn["sharehi"] = dn.share > dn.share.median()
    out["down: fwd14 by trend x share>median"] = dn.groupby(["trend", "sharehi"]).apply(summ)
    out["down: fwd14 by agit x share>median"] = dn.groupby(["agit", "sharehi"]).apply(summ)
    out["down: fwd14 by coin x share>median"] = dn.groupby(["coin", "sharehi"]).apply(summ).unstack()
    out["corr down share vs f14 (spearman)"] = str(stats.spearmanr(dn.share, dn.f14, nan_policy="omit"))
    out["corr all eff vs f14 (spearman)"] = str(stats.spearmanr(D.eff, D.f14, nan_policy="omit"))
    out["corr all eff vs f28 (spearman)"] = str(stats.spearmanr(D.eff, D.f28, nan_policy="omit"))
    return out

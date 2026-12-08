def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hold = {}
    for coin, wins in bars.items():
        for h in (14, 28):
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
            n = len(c)
            for t in range(28, n, 14):
                win = r[t - 27:t + 1]
                if np.isnan(win).any():
                    continue
                lr = np.log1p(win)
                netl = lr.sum()
                absum = np.abs(lr).sum()
                eff = netl / absum if absum > 0 else 0
                top = np.sort(lr)[:3].sum() if netl < 0 else np.sort(lr)[-3:].sum()
                share = top / netl if netl != 0 else np.nan
                d = {"coin": coin, "w": int(w[1:]), "day": ts[t], "netl": netl, "eff": eff,
                     "share": share, "trend": tr[t], "agit": ag[t]}
                for h in (14, 28):
                    d[f"f{h}"] = (c[t + h] / c[t] - 1 - hold[(coin, h)]) if t + h < n else np.nan
                rows.append(d)
    D = pd.DataFrame(rows)

    def summ(g, col="f28"):
        g = g.dropna(subset=[col])
        if len(g) < 5:
            return pd.Series({"n": len(g)})
        m = g[col].mean()
        ds = g.groupby("day")[col].apply(lambda x: (x - m).sum())
        G = len(ds)
        se = np.sqrt((ds ** 2).sum() * G / max(G - 1, 1)) / len(g)
        return pd.Series({"n": len(g), "days": G, "mean": m, "t": m / se if se > 0 else np.nan})

    out = {}
    dn = D[D.netl < 0].copy()
    up = D[D.netl > 0].copy()
    # smoothness of a fall: -eff in (0,1], 1 = every day down
    dn["sm"] = -dn.eff
    dn["smq"] = pd.qcut(dn.sm.rank(method="first"), 3, labels=["jumpy", "mid", "smooth"])
    up["smq"] = pd.qcut(up.eff.rank(method="first"), 3, labels=["jumpy", "mid", "smooth"])
    for h in (14, 28):
        out[f"down: f{h} by smoothness tercile"] = dn.groupby("smq").apply(lambda g: summ(g, f"f{h}"))
        out[f"up: f{h} by smoothness tercile"] = up.groupby("smq").apply(lambda g: summ(g, f"f{h}"))
    dn["half"] = np.where(dn.w <= 12, "w1-12", "w13-18")
    out["down: f28 by half x smooth tercile"] = dn.groupby(["half", "smq"]).apply(summ)
    out["down: f28 by trend x smooth tercile"] = dn.groupby(["trend", "smq"]).apply(summ)
    out["down: f28 by agit x smooth tercile"] = dn.groupby(["agit", "smq"]).apply(summ)
    # graded: signal = netl * smoothness (smooth, deep fall) ; short side
    dn["sig"] = dn.sm * (-dn.netl)
    dn["sigq"] = pd.qcut(dn.sig.rank(method="first"), 4, labels=["s1", "s2", "s3", "s4"])
    out["down: f28 by depth*smoothness quartile"] = dn.groupby("sigq").apply(summ)
    for h in (14, 28):
        x = dn.dropna(subset=[f"f{h}"])
        out[f"spearman down smoothness vs f{h}"] = str(stats.spearmanr(x.sm, x[f"f{h}"]))
        out[f"spearman down share vs f{h}"] = str(stats.spearmanr(x.share, x[f"f{h}"]))
    # combined smooth-trend signed: eff * |netl| vs f28 all
    D["ss"] = D.eff
    x = D.dropna(subset=["f28"])
    out["spearman all signed eff vs f28"] = str(stats.spearmanr(x.ss, x.f28))
    return out

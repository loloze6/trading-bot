def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []; daily = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rr = (h - l) / c
            wid = rr.rolling(10).mean() / rr.rolling(90, min_periods=30).mean() - 1
            fwd = c.shift(-H) / c - 1
            p1 = c / c.shift(1) - 1
            p10 = c / c.shift(10) - 1
            vol60 = p1.rolling(60, min_periods=20).std()
            reg = b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)
            for i in range(0, len(b), H):
                if i + H < len(b):
                    rows.append(dict(coin=coin, w=w, reg=reg[i], fwd=fwd[i], wid=wid[i], p10=p10[i],
                                     ts=pd.Timestamp(b["timestamp"][i])))
            nxt = c.shift(-1) / c - 1
            for i in range(len(b) - 1):
                daily.append(dict(coin=coin, w=w, reg=reg[i], nxt=nxt[i], p1z=p1[i] / vol60[i] if vol60[i] > 0 else np.nan,
                                  ts=pd.Timestamp(b["timestamp"][i])))
    g = pd.DataFrame(rows).dropna(subset=["fwd"])
    g["ex"] = g["fwd"] - g.groupby("coin")["fwd"].transform("mean")
    d = pd.DataFrame(daily).dropna(subset=["nxt"])
    d["ex"] = d["nxt"] - d.groupby("coin")["nxt"].transform("mean")
    out = {}
    def pooled_t(df, col="ex"):
        s = df.groupby("ts")[col].sum(); n = len(df)
        m = df[col].mean()
        se = np.sqrt((s - df.groupby("ts")[col].count() * m).pow(2).sum()) / n
        return m, m / se if se > 0 else np.nan, df["ts"].nunique()
    fc = g[g.reg == "falling_calm"].dropna(subset=["wid"])
    r = []
    for name, s in [("all", g[g.reg == "falling_calm"]), ("wid<0", fc[fc.wid < 0]), ("wid>=0", fc[fc.wid >= 0])]:
        m, t, nd = pooled_t(s); r.append(dict(grp=name, n=len(s), days=nd, mean=m, t=t))
    out["falling calm ex10 pooled t"] = pd.DataFrame(r).round(4)
    out["falling calm ex10 by coin"] = g[g.reg == "falling_calm"].groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    g["yr"] = g.ts.dt.year
    out["falling calm ex10 by year"] = g[g.reg == "falling_calm"].groupby("yr")["ex"].agg(["count", "mean"]).round(4)
    rho, p = stats.spearmanr(fc["p10"], fc["ex"], nan_policy="omit")
    out["falling calm spearman past10 vs ex10"] = f"rho {rho:.3f} p {p:.3f} n {len(fc)}"
    rho, p = stats.spearmanr(fc["wid"], fc["ex"])
    out["falling calm spearman wid vs ex10"] = f"rho {rho:.3f} p {p:.3f}"
    dz = d.dropna(subset=["p1z"]).copy()
    dz["q"] = pd.qcut(dz["p1z"].rank(method="first"), 5, labels=False)
    rr_ = []
    for (rg, q), s in dz.groupby(["reg", "q"]):
        if len(s) >= 40:
            m, t, nd = pooled_t(s); rr_.append(dict(reg=rg, q=q, n=len(s), mean=m, t=t))
    out["next-day ex by regime x prior-day scaled return quintile"] = pd.DataFrame(rr_).round(4)
    return out

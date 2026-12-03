def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            hi = c.rolling(14, min_periods=14).max()
            depth = (c - hi) / hi / sd
            r14 = (c / c.shift(14) - 1) / (sd * np.sqrt(14))
            fc = df["forecast"].astype(float)
            reg = df["regime_trend"].astype(str) + " " + df["regime_agitation"].astype(str)
            n = len(df)
            for h in (3, 5, 7, 10):
                fwd = c.shift(-h) / c - 1
                for off in range(h):
                    for i in range(off, n - h, h):
                        rows.append(dict(coin=coin, w=w, h=h, off=off, reg=reg[i], depth=depth[i],
                                         r14=r14[i], fc=fc[i], fwd=fwd[i], sdh=sd[i] * np.sqrt(h),
                                         day=pd.Timestamp(df["timestamp"][i]).floor("D")))
    R = pd.DataFrame(rows)
    R["drift"] = R[R.off == 0].groupby(["coin", "h"])["fwd"].transform("mean")
    R["drift"] = R.groupby(["coin", "h"])["drift"].transform("max")
    R["ex"] = R["fwd"] - R["drift"]
    F = R[R.reg == "falling calm"].dropna(subset=["depth", "fwd", "r14"]).copy()
    def tday(g, col):
        m = g[col].mean()
        se = np.sqrt(((g[col] - m).groupby(g["day"]).sum() ** 2).sum()) / len(g)
        return m / se if se > 0 else np.nan
    def summ(g):
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean_ex=g["ex"].mean(),
                              mean_tot=g["fwd"].mean(), t_ex=tday(g, "ex"), t_tot=tday(g, "fwd"),
                              strength=(g["ex"] / g["sdh"]).mean()))
    out = {}
    F["s_r14"] = np.clip(-F["r14"], 0, None)
    F["s_dep"] = -F["depth"]
    for col in ("s_r14", "s_dep", "fc"):
        sgn = -1 if col == "fc" else 1
        F["sc_" + col] = (sgn * F[col] / F.groupby(["h", "off"])[col].transform(lambda s: s.abs().mean())) * (-F["ex"])
    res = []
    for (h, off), g in F.groupby(["h", "off"]):
        d = dict(h=h, off=off, n=len(g))
        for col in ("s_r14", "s_dep", "fc"):
            d["t_" + col] = tday(g, "sc_" + col)
            d["rho_" + col] = stats.spearmanr(g[col], -g["ex"] if col != "fc" else g["ex"])[0]
        res.append(d)
    res = pd.DataFrame(res)
    out["graded score t per grid offset"] = res.groupby("h")[["n", "t_s_r14", "t_s_dep", "t_fc", "rho_s_r14", "rho_s_dep", "rho_fc"]].agg(["mean", "min"]).round(3)
    G = F[F.off == 0].copy()
    G["rq"] = G.groupby("h")["r14"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["r14 tercile (0 most down), off 0"] = G.groupby(["h", "rq"]).apply(summ).round(4)
    top = G[(G.h == 10) & (G.rq == 0)]
    out["h10 most-down r14 tercile by window"] = top.groupby("w").apply(summ).round(4)
    out["h10 most-down r14 tercile by coin"] = top.groupby("coin").apply(summ).round(4)
    out["h10 all falling calm by window"] = G[G.h == 10].groupby("w").apply(summ).round(4)
    return out

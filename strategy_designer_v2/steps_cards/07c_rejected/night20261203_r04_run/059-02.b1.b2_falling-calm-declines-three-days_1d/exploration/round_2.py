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
            hi = c.rolling(14, min_periods=14).max()
            sd = r.rolling(30, min_periods=20).std()
            depth = (c - hi) / hi / sd
            fc = df["forecast"].astype(float)
            reg = df["regime_trend"].astype(str) + " " + df["regime_agitation"].astype(str)
            n = len(df)
            for h in (3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, reg=reg[i], depth=depth[i], fc=fc[i],
                                     fwd=fwd[i], sdh=sd[i] * np.sqrt(h),
                                     day=pd.Timestamp(df["timestamp"][i]).floor("D")))
    R = pd.DataFrame(rows)
    R["drift"] = R.groupby(["coin", "h"])["fwd"].transform("mean")
    R["ex"] = R["fwd"] - R["drift"]
    F = R[(R.reg == "falling calm")].dropna(subset=["depth", "fwd"]).copy()
    out = {}
    def tday(g, col):
        s = g.groupby("day")[col].sum()
        m = g[col].mean()
        se = np.sqrt(((g[col] - m).groupby(g["day"]).sum() ** 2).sum()) / len(g)
        return m / se if se > 0 else np.nan
    def summ(g):
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean_ex=g["ex"].mean(),
                              mean_tot=g["fwd"].mean(), t_ex_day=tday(g, "ex"), t_tot_day=tday(g, "fwd"),
                              strength=(g["ex"] / g["sdh"]).mean()))
    out["fc: forecast vs depth"] = F.groupby("h").apply(lambda g: pd.Series(dict(
        share_fc_nonzero=(g.fc != 0).mean(),
        spearman_fc_depth=stats.spearmanr(g.fc, g.depth)[0],
        rho_fc_ex=stats.spearmanr(g.fc, g.ex)[0], p_fc_ex=stats.spearmanr(g.fc, g.ex)[1])))
    F["fq"] = F.groupby("h")["fc"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["fc tercile of forecast (0 most short)"] = F.groupby(["h", "fq"]).apply(summ)
    F["dq"] = F.groupby("h")["depth"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
    out["depth tercile (0 deepest), day t"] = F.groupby(["h", "dq"]).apply(summ)
    F["half"] = np.where(F.w.isin(["w3","w4","w5","w6","w7","w8","w9","w10"]), "early", "late")
    out["deepest tercile h3 by half"] = F[(F.h == 3) & (F.dq == 0)].groupby("half").apply(summ)
    out["deepest tercile h3 by coin"] = F[(F.h == 3) & (F.dq == 0)].groupby("coin").apply(summ)
    out["shallowest tercile h3 by coin"] = F[(F.h == 3) & (F.dq == 2)].groupby("coin").apply(summ)
    # graded score: -depth scaled short gain
    F["score"] = (-F["depth"] / F.groupby("h")["depth"].transform(lambda s: s.abs().mean())) * (-F["ex"])
    out["raw-depth weighted short excess"] = F.groupby("h").apply(lambda g: pd.Series(dict(
        n=len(g), mean=g.score.mean(), t_day=tday(g, "score"))))
    return out

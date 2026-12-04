def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    import numpy.linalg as la
    out = {}
    rows = []
    for H in (5, 10, 20):
        allret = {}
        for coin, wins in data["bars"].items():
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            allret[coin] = np.mean(rs) if rs else np.nan
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                ret20 = pd.Series(c).pct_change(20).values
                col = "debug_info.components.steady_rise.last_history_value"
                raw = b[col] if col in b.columns else pd.Series(np.nan, index=b.index)
                for i in range(0, len(c) - H, H):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "calm":
                        continue
                    rows.append(dict(H=H, coin=coin, w=w, day=str(b.loc[i, "timestamp"])[:10],
                                     year=str(b.loc[i, "timestamp"])[:4],
                                     f=float(b.loc[i, "forecast"]), raw=raw.iloc[i], r20=ret20[i],
                                     ex=c[i + H] / c[i] - 1 - allret[coin], tot=c[i + H] / c[i] - 1))
    df = pd.DataFrame(rows)
    def tt(x):
        x = pd.Series(x).dropna()
        return x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan
    def summ(g):
        return pd.Series(dict(n=len(g), npos=int((g.f > 0).sum()), mean_ex=g.ex.mean(), t_ex=tt(g.ex),
                              mean_tot=g.tot.mean(), ex_pos=g.ex[g.f > 0].mean(), ex_zero=g.ex[g.f <= 0].mean(),
                              corr=g.f.corr(g.ex)))
    d10 = df[df.H == 10].copy()
    pos = d10.f > 0
    d10["fbin"] = "f0"
    try:
        d10.loc[pos, "fbin"] = pd.qcut(d10.loc[pos, "f"].rank(method="first"), 3, labels=["lo", "mid", "hi"]).astype(str)
    except Exception as e:
        out["fbin_err"] = str(e)
    out["by_fbin_H10"] = d10.groupby("fbin").apply(lambda g: pd.Series(dict(n=len(g), mean_ex=g.ex.mean(), t_ex=tt(g.ex), mean_tot=g.tot.mean(), mean_f=g.f.mean())))
    for H in (5, 10, 20):
        d = df[df.H == H]
        s = stats.linregress(d.f, d.ex)
        dp = d[d.f > 0]
        out[f"slope_H{H}"] = f"n={len(d)} slope={s.slope:.5f} t={s.slope/s.stderr:.2f} pos={len(dp)} ex_pos={dp.ex.mean():.4f} ex_zero={d[d.f<=0].ex.mean():.4f} tdiff={stats.ttest_ind(dp.ex, d[d.f<=0].ex, equal_var=False).statistic:.2f}"
    out["by_coin_H10"] = d10.groupby("coin").apply(summ)
    out["by_year_H10"] = d10.groupby("year").apply(summ)
    out["by_window_H10"] = d10.groupby("w").apply(lambda g: pd.Series(dict(n=len(g), npos=int((g.f > 0).sum()), ex_pos=g.ex[g.f > 0].mean(), ex_zero=g.ex[g.f <= 0].mean())))
    d = d10.dropna(subset=["raw", "r20"])
    if len(d) > 10:
        X = np.column_stack([np.ones(len(d)), d.raw.astype(float), d.r20])
        beta, *_ = la.lstsq(X, d.ex.values, rcond=None)
        res = d.ex.values - X @ beta
        s2 = res @ res / (len(d) - 3)
        se = np.sqrt(np.diag(s2 * la.inv(X.T @ X)))
        out["raw_and_r20_on_ex_H10"] = f"n={len(d)} b_raw={beta[1]:.4f} t={beta[1]/se[1]:.2f} b_r20={beta[2]:.4f} t={beta[2]/se[2]:.2f} corr_raw_r20={d.raw.astype(float).corr(d.r20):.2f}"
    dd = d10.dropna(subset=["r20"]).copy()
    dd["r20bin"] = pd.qcut(dd.r20.rank(method="first"), 3, labels=["r_lo", "r_mid", "r_hi"])
    out["by_r20_H10"] = dd.groupby("r20bin").apply(summ)
    out["raw_nonnull_share"] = float(d10.raw.notna().mean())
    return out

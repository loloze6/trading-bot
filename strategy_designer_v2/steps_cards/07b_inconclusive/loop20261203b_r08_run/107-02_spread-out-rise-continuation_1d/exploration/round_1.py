def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    # coin mean 10-bar return over all windows (grid), for several horizons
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
                raw = b.get("debug_info.components.steady_rise.last_history_value")
                for i in range(0, len(c) - H, H):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "calm":
                        continue
                    rows.append(dict(H=H, coin=coin, w=w, day=str(b.loc[i, "timestamp"])[:10],
                                     year=str(b.loc[i, "timestamp"])[:4],
                                     f=b.loc[i, "forecast"], raw=(raw.iloc[i] if raw is not None else np.nan),
                                     r20=ret20[i],
                                     ex=c[i + H] / c[i] - 1 - allret[coin], tot=c[i + H] / c[i] - 1))
    df = pd.DataFrame(rows)
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g.ex.mean(), t=(g.ex.mean() / (g.ex.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan), mean_tot=g.tot.mean()))
    d10 = df[df.H == 10].copy()
    d10["fbin"] = np.where(d10.f <= 0, "f0", pd.qcut(d10.f.where(d10.f > 0), 3, labels=["lo", "mid", "hi"]).astype(str))
    out["by_fbin_H10"] = d10.groupby("fbin").apply(summ)
    for H in (5, 10, 20):
        d = df[df.H == H]
        s = stats.linregress(d.f, d.ex)
        out[f"slope_H{H}"] = f"n={len(d)} slope={s.slope:.5f} t={s.slope/s.stderr:.2f} pos={int((d.f>0).sum())}"
    out["by_coin_H10"] = d10.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), npos=(g.f > 0).sum(),
        corr=g.f.corr(g.ex), ex_pos=g.ex[g.f > 0].mean(), ex_zero=g.ex[g.f <= 0].mean())))
    out["by_year_H10"] = d10.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), npos=(g.f > 0).sum(),
        corr=g.f.corr(g.ex), ex_pos=g.ex[g.f > 0].mean(), ex_zero=g.ex[g.f <= 0].mean())))
    # raw steadiness vs return, controlling for 20d rise
    d = d10.dropna(subset=["raw", "r20"])
    import numpy.linalg as la
    X = np.column_stack([np.ones(len(d)), d.raw, d.r20])
    beta, *_ = la.lstsq(X, d.ex.values, rcond=None)
    res = d.ex.values - X @ beta
    s2 = res @ res / (len(d) - 3)
    se = np.sqrt(np.diag(s2 * la.inv(X.T @ X)))
    out["raw_and_r20_on_ex_H10"] = f"n={len(d)} b_raw={beta[1]:.4f} t={beta[1]/se[1]:.2f} b_r20={beta[2]:.4f} t={beta[2]/se[2]:.2f}"
    out["corr_raw_r20"] = float(d.raw.corr(d.r20))
    d10["r20bin"] = pd.qcut(d10.r20, 3, labels=["r_lo", "r_mid", "r_hi"])
    out["by_r20_H10"] = d10.groupby("r20bin").apply(lambda g: pd.Series(dict(n=len(g), corr_f=g.f.corr(g.ex), ex=g.ex.mean(), ex_pos=g.ex[g.f>0].mean(), ex_zero=g.ex[g.f<=0].mean())))
    return out

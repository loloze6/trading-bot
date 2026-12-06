def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for w, df in ws.items():
            c = df["close"].reset_index(drop=True).astype(float)
            tr = df["regime_trend"].reset_index(drop=True)
            ag = df["regime_agitation"].reset_index(drop=True)
            ts = pd.to_datetime(df["timestamp"].reset_index(drop=True))
            ret1 = c.pct_change()
            r5 = c / c.shift(5) - 1
            r20 = c / c.shift(20) - 1
            up20 = (ret1 > 0).astype(float).rolling(20).mean()
            up10 = (ret1 > 0).astype(float).rolling(10).mean()
            vol20 = ret1.rolling(20).std()
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(c), h)
                for i in idx:
                    if i + h >= len(c):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, year=ts[i].year, day=ts[i].normalize(),
                                     rc=(tr[i] == "rising" and ag[i] == "calm"),
                                     fwd=fwd[i], r5=r5[i], r20=r20[i], up20=up20[i], up10=up10[i],
                                     eff=r20[i] / (vol20[i] * np.sqrt(20)) if vol20[i] > 0 else np.nan))
    d = pd.DataFrame(rows)
    dr = d.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(dr, on=["coin", "h"])
    d["ex"] = d["fwd"] - d["drift"]
    rc = d[d.rc]
    summ = []
    for h in H:
        s = rc[rc.h == h]
        rec = dict(h=h, n=len(s), days=s.day.nunique(), mean_fwd=s.fwd.mean(), mean_ex=s.ex.mean(),
                   t_ex=stats.ttest_1samp(s.ex.dropna(), 0).statistic)
        for f in ["r5", "r20", "up20", "up10"]:
            ss = s.dropna(subset=[f, "ex"])
            if len(ss) > 10:
                r, p = stats.spearmanr(ss[f], ss.ex)
                rec["rho_" + f] = r
                rec["n_" + f] = len(ss)
        # up20 partial: residual of up20 on r20
        ss = s.dropna(subset=["up20", "r20", "ex"])
        if len(ss) > 20:
            X = np.column_stack([np.ones(len(ss)), ss.r20, ss.up20])
            b, *_ = np.linalg.lstsq(X, ss.ex, rcond=None)
            res = ss.ex - X @ b
            s2 = (res ** 2).sum() / (len(ss) - 3)
            se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
            rec["b_up20_given_r20"] = b[2]; rec["t_up20_given_r20"] = b[2] / se[2]
            rec["t_r20_given_up20"] = b[1] / se[1]
        summ.append(rec)
    out["rising_calm_by_horizon"] = pd.DataFrame(summ).round(4)
    # quintiles at h=5,10,20 for r5 and up20
    for h in [5, 10, 20]:
        s = rc[rc.h == h].copy()
        for f in ["r5", "up20", "r20"]:
            ss = s.dropna(subset=[f])
            ss["q"] = pd.qcut(ss[f].rank(method="first"), 4, labels=False)
            out[f"q_{f}_h{h}"] = ss.groupby("q").agg(n=("ex", "size"), fmean=(f, "mean"), fwd=("fwd", "mean"), ex=("ex", "mean")).round(4)
    s = rc[rc.h == 10]
    out["coin_h10"] = s.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), fwd=g.fwd.mean(), ex=g.ex.mean(),
        rho_r5=stats.spearmanr(g.r5, g.ex, nan_policy="omit")[0], rho_up20=stats.spearmanr(g.up20, g.ex, nan_policy="omit")[0]))).round(3)
    out["year_h10"] = s.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), fwd=g.fwd.mean(), ex=g.ex.mean(),
        rho_r5=stats.spearmanr(g.r5, g.ex, nan_policy="omit")[0], rho_up20=stats.spearmanr(g.up20, g.ex, nan_policy="omit")[0]))).round(3)
    # all regimes comparison h=10
    a = d[d.h == 10]
    out["all_vs_rc_h10"] = a.groupby("rc").agg(n=("ex", "size"), fwd=("fwd", "mean"), ex=("ex", "mean")).round(4)
    return out

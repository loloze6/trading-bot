def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    recs = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            dsl = c.rolling(30, min_periods=30).apply(lambda x: int(np.argmin(x[::-1])), raw=True)
            lo30 = c.rolling(30, min_periods=30).min()
            vol20 = r1.rolling(20).std()
            vol60 = r1.rolling(60).std()
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            al = b["postRebalance_current_allocation"].astype(float)
            fc = b["forecast"].astype(float)
            pos_gain = al * (c.shift(-1) / c - 1)
            df = pd.DataFrame(dict(coin=coin, win=w, i=np.arange(len(b)), c=c, dsl=dsl, r1=r1,
                                   vol20=vol20, vratio=vol20 / vol60, reg=reg, al=al, fc=fc, pg=pos_gain,
                                   dd=c / lo30 - 1))
            for H in [1, 3, 5, 10]:
                df["f%d" % H] = c.shift(-H) / c - 1
            recs.append(df)
    A = pd.concat(recs)
    res = []
    for H in [1, 3, 5, 10]:
        for off in range(H):
            g = A[(A.i % H) == off].dropna(subset=["f%d" % H])
            dr = g.groupby("coin")["f%d" % H].mean()
            g = g.assign(ex=g["f%d" % H] - g["coin"].map(dr))
            R = g[g.reg].dropna(subset=["dsl"])
            if len(R) < 10: continue
            fresh = R[R.dsl <= 4]["ex"]; old = R[R.dsl > 4]["ex"]
            rho = stats.spearmanr(-R["dsl"], R["ex"]).correlation
            t = stats.ttest_ind(fresh, old, equal_var=False).statistic
            vlo = R[R.vratio <= R.vratio.median()]["ex"]; vhi = R[R.vratio > R.vratio.median()]["ex"]
            res.append(dict(H=H, off=off, n=len(R), nfresh=len(fresh), fresh=fresh.mean(), old=old.mean(),
                            t_fresh_old=t, rho_recency=rho, ex_vratio_hi_minus_lo=vhi.mean() - vlo.mean(),
                            t_vr=stats.ttest_ind(vhi, vlo, equal_var=False).statistic))
    out["recency_by_horizon_offset"] = pd.DataFrame(res).set_index(["H", "off"])
    # daily level in regime: position gain by forecast bucket and by dsl bucket
    R = A[A.reg].dropna(subset=["f1"])
    R = R.assign(dslb=pd.cut(R.dsl, [-1, 0, 2, 6, 14, 29]))
    out["daily_by_dsl"] = R.groupby("dslb").agg(n=("f1", "size"), next1=("f1", "mean"), al=("al", "mean"), pg=("pg", "mean"))
    out["daily_by_r1_quint"] = R.groupby(pd.qcut(R.r1.rank(method="first"), 5, labels=False)).agg(
        n=("f1", "size"), r1=("r1", "mean"), next1=("f1", "mean"), f5=("f5", "mean"))
    out["daily_by_vratio_quint"] = R.dropna(subset=["vratio"]).pipe(lambda d: d.groupby(pd.qcut(d.vratio.rank(method="first"), 5, labels=False)).agg(
        n=("f1", "size"), vr=("vratio", "mean"), next1=("f1", "mean"), f5=("f5", "mean")))
    out["daily_by_dd_quint"] = R.dropna(subset=["dd"]).pipe(lambda d: d.groupby(pd.qcut(d.dd.rank(method="first"), 5, labels=False)).agg(
        n=("f1", "size"), dd=("dd", "mean"), next1=("f1", "mean"), f5=("f5", "mean")))
    # book: largest gain/loss days, what precedes
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            D.append(d.assign(coin=coin, win=w))
    D = pd.concat(D).dropna(subset=["book_return"])
    D = D[D.book_return != 0]
    out["book_days_n_mean_t"] = pd.Series(dict(n=len(D), mean=D.book_return.mean(),
                                              t=D.book_return.mean() / D.book_return.std() * np.sqrt(len(D))))
    q = D.book_return.quantile([0.05, 0.95])
    out["book_tail_counts_by_coin"] = pd.DataFrame(dict(loss=D[D.book_return <= q.iloc[0]].groupby("coin").size(),
                                                        gain=D[D.book_return >= q.iloc[1]].groupby("coin").size()))
    out["book_by_coin_window_sum"] = D.groupby(["coin", "win"])["book_return"].agg(["count", "sum"])
    return out

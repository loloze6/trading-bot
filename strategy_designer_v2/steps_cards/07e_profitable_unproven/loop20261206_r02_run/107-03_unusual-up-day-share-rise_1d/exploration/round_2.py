def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    bars = data["bars"]
    H = [3, 5, 10]
    feats = []; allf = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.reset_index(drop=True)
            cl = b["close"]; c = cl.values; n = len(c)
            r1 = cl.pct_change()
            up = (r1 > 0).astype(float).where(r1.notna())
            sh20 = up.rolling(20).mean()
            ret20 = cl / cl.shift(20) - 1
            lr = np.log(cl).diff()
            vol20 = r1.rolling(20).std()
            eff = ret20 / (vol20 * np.sqrt(20))
            peff = lr.rolling(20).sum() / lr.abs().rolling(20).sum()
            maxup = r1.rolling(20).max()
            topshare = r1.clip(lower=0).rolling(20).max() / r1.clip(lower=0).rolling(20).sum()
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            alloc = b["postRebalance_current_allocation"]
            for h in H:
                for i in range(0, n - h, h):
                    allf.append((coin, h, c[i+h]/c[i]-1))
                    if b.regime_trend[i] == "rising" and b.regime_agitation[i] == "calm":
                        feats.append(dict(coin=coin, win=w, h=h, day=day[i], fwd=c[i+h]/c[i]-1,
                                          fc=b.forecast[i], sh20=sh20[i], ret20=ret20[i], vol20=vol20[i],
                                          eff=eff[i], peff=peff[i], topshare=topshare[i], alloc=alloc[i]))
    F = pd.DataFrame(feats)
    A = pd.DataFrame(allf, columns=["coin", "h", "r"]).groupby(["coin", "h"])["r"].mean()
    F["ex_ret"] = F.fwd - np.array([A[(a, h)] for a, h in zip(F.coin, F.h)])
    F["year"] = pd.to_datetime(F.day).dt.year
    # multivariate: eff vs ret20, peff vs ret20, sh20 vs ret20, topshare
    res = []
    for h in H:
        s = F[F.h == h].dropna(subset=["eff", "ret20", "peff", "sh20", "topshare", "ex_ret"])
        for cols in [["eff"], ["eff", "ret20"], ["peff"], ["peff", "ret20"], ["sh20", "ret20"], ["topshare"], ["topshare", "ret20"], ["ret20", "vol20"]]:
            X = np.column_stack([np.ones(len(s))] + [s[c].values for c in cols])
            y = s.ex_ret.values
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            e = y - X @ beta
            # day-clustered SE
            XtXi = np.linalg.inv(X.T @ X)
            g = pd.DataFrame(X * e[:, None]).groupby(s.day.values).sum().values
            V = XtXi @ (g.T @ g) @ XtXi
            se = np.sqrt(np.diag(V))
            res.append(dict(h=h, model="+".join(cols), n=len(s), days=s.day.nunique(),
                            b1=beta[1], t1=beta[1]/se[1],
                            b2=(beta[2] if len(cols) > 1 else np.nan), t2=(beta[2]/se[2] if len(cols) > 1 else np.nan)))
    out["multivariate, day-clustered t"] = pd.DataFrame(res)
    s5 = F[F.h == 5].dropna(subset=["eff", "ex_ret"]).copy()
    s5["q_eff"] = pd.qcut(s5.eff.rank(method="first"), 4, labels=False)
    out["h5 by eff quartile"] = s5.groupby("q_eff").agg(n=("ex_ret", "size"), mean_ex=("ex_ret", "mean"),
        mean_fwd=("fwd", "mean"), mean_eff=("eff", "mean"), mean_ret20=("ret20", "mean"), mean_alloc=("alloc", "mean"))
    s10 = F[F.h == 10].dropna(subset=["eff", "ex_ret"]).copy()
    s10["q_eff"] = pd.qcut(s10.eff.rank(method="first"), 4, labels=False)
    out["h10 by eff quartile"] = s10.groupby("q_eff").agg(n=("ex_ret", "size"), mean_ex=("ex_ret", "mean"),
        mean_fwd=("fwd", "mean"), mean_ret20=("ret20", "mean"), mean_alloc=("alloc", "mean"))
    # robustness: eff slope h5 per coin, and leave-one-coin-out, per year
    rr = []
    for coin, s in s5.groupby("coin"):
        if len(s) > 8:
            r = stats.linregress(s.eff, s.ex_ret); rr.append(dict(group=coin, n=len(s), slope=r.slope, t=r.slope/r.stderr))
    for coin in s5.coin.unique():
        s = s5[s5.coin != coin]
        r = stats.linregress(s.eff, s.ex_ret); rr.append(dict(group="without "+coin, n=len(s), slope=r.slope, t=r.slope/r.stderr))
    for y, s in s5.groupby("year"):
        if len(s) > 8:
            r = stats.linregress(s.eff, s.ex_ret); rr.append(dict(group="year "+str(y), n=len(s), slope=r.slope, t=r.slope/r.stderr))
    out["h5 eff slope robustness"] = pd.DataFrame(rr)
    # book allocation vs features (daily grid h=1)
    s1 = F[F.h == 3].dropna(subset=["eff", "fc", "sh20"])
    out["corr of alloc with features (h3 grid)"] = s1[["alloc", "fc", "eff", "ret20", "sh20", "peff"]].corr()["alloc"]
    return out

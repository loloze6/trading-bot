def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            r1 = pd.Series(c).pct_change().values
            for t in range(28, n):
                win = r1[t-27:t+1]
                ret28 = c[t]/c[t-28]-1
                losses = -win[win < 0]; gains = win[win > 0]
                sl = losses.sum(); sg = gains.sum()
                ls = 1 - np.sort(losses)[::-1][:3].sum()/sl if sl > 0 else np.nan
                gs = 1 - np.sort(gains)[::-1][:3].sum()/sg if sg > 0 else np.nan
                d = dict(coin=coin, w=w, pos=t, ret28=ret28, ls=ls, gs=gs,
                         nup=(win > 0).sum(), absr=np.nanmean(np.abs(win)),
                         ag=b["regime_agitation"].iat[t], tr=b["regime_trend"].iat[t],
                         day=str(b["timestamp"].iat[t])[:10], year=str(b["timestamp"].iat[t])[:4],
                         wn=int(w[1:]))
                for h in (7, 14, 28):
                    d[f"f{h}"] = c[t+h]/c[t]-1 if t+h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    df["steady"] = np.where(df.ret28 < 0, df.ls, df.gs)
    df["dir"] = np.sign(df.ret28)
    df["eff"] = df.ret28 / (df.absr * 28)   # path efficiency: net move over summed path
    def ct(x, y, day):
        X = np.column_stack([np.ones(len(x)), x]); beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta; XtX = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for d_ in np.unique(day):
            m = day == d_; s = X[m].T @ e[m]; S += np.outer(s, s)
        G = len(np.unique(day)); V = XtX @ S @ XtX * G/(G-1)
        return beta[1], beta[1]/np.sqrt(V[1, 1]), G
    res = []
    for h in (7, 14, 28):
        g = df[df.pos % h == 0].dropna(subset=[f"f{h}", "steady"]).copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g.coin.map(drift)
        g["cont"] = g.dir * g.ex
        for ag in ("agitated", "calm"):
            for side in (-1, 1):
                s = g[(g.dir == side) & (g.ag == ag)]
                for var in ("ret28", "steady", "eff"):
                    b_, t_, G = ct(s[var].values.astype(float), s.ex.values.astype(float), s.day.values)
                    res.append(dict(h=h, ag=ag, side="fall" if side < 0 else "rise", var=var,
                                    n=len(s), days=G, slope=b_, t_clustered=t_))
                e_ = s.ex.values; res.append(dict(h=h, ag=ag, side="fall" if side < 0 else "rise",
                    var="mean_ex", n=len(s), days=s.day.nunique(), slope=e_.mean(),
                    t_clustered=stats.ttest_1samp(s.groupby("day").ex.sum(), 0).statistic))
    out = {"clustered slopes of ex on var": pd.DataFrame(res).round(4)}
    g = df[df.pos % 14 == 0].dropna(subset=["f14", "steady"]).copy()
    g["ex"] = g.f14 - g.coin.map(g.groupby("coin").f14.mean())
    for ag in ("agitated", "calm"):
        for side, nm in ((1, "rise"), (-1, "fall")):
            s = g[(g.ag == ag) & (g.dir == side)].copy()
            s["half"] = np.where(s.wn <= 9, "w1-9", "w10-18")
            out[f"{ag} {nm} 14d by half"] = s.groupby("half").agg(n=("ex", "size"), ex=("ex", "mean"))
            out[f"{ag} {nm} 14d by trend"] = s.groupby("tr").agg(n=("ex", "size"), ex=("ex", "mean"))
            s["sq"] = pd.qcut(s.steady, 3, labels=False, duplicates="drop")
            out[f"{ag} {nm} 14d by steady tercile"] = s.groupby("sq").agg(n=("ex", "size"), ex=("ex", "mean"), ret28=("ret28", "mean"))
    return out

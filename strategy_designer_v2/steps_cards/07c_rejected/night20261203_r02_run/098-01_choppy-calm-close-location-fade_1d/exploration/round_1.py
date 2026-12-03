def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values; o = b["open"].values
            n = len(b)
            rng = h - l
            cl = np.where(rng > 0, (c - l) / np.where(rng > 0, rng, 1), np.nan)
            for H in (1, 2, 3, 5):
                for i in range(0, n - H, H):
                    rows.append(dict(coin=coin, win=w, H=H, i=i, ts=b["timestamp"].iloc[i],
                                     cl=cl[i], ret=c[i+H]/c[i]-1,
                                     dayret=c[i]/o[i]-1, rngpct=rng[i]/c[i],
                                     ret1prev=(c[i]/c[i-1]-1) if i > 0 else np.nan,
                                     ret5prev=(c[i]/c[i-5]-1) if i >= 5 else np.nan,
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["mu"] = df.groupby(["coin", "H"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["mu"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    reg = df[(df.tr == "choppy") & (df.ag == "calm")].copy()
    out = {}
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex_pct=g.ex.mean()*100,
                              t=g.ex.mean()/(g.ex.std(ddof=1)/np.sqrt(len(g))) if len(g) > 2 else np.nan))
    r1 = reg[reg.H == 1].copy()
    r1["clq"] = pd.qcut(r1.cl, 5, labels=False)
    out["H1 by close-location quintile (choppy calm)"] = r1.groupby("clq").apply(summ)
    out["H1 by coin"] = r1.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), corr_cl_ex=g.cl.corr(g.ex), mean_ex_pct=g.ex.mean()*100)))
    out["H1 corr by window"] = r1.groupby("win").apply(lambda g: pd.Series(dict(n=len(g), corr=g.cl.corr(g.ex))))
    out["H1 corr by year"] = r1.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), corr=g.cl.corr(g.ex))))
    res = {}
    for H in (1, 2, 3, 5):
        g = reg[reg.H == H].dropna(subset=["cl"])
        for v in ["cl", "dayret", "rngpct", "ret1prev", "ret5prev"]:
            gg = g.dropna(subset=[v])
            r, p = stats.spearmanr(gg[v], gg.ex)
            res[(H, v)] = dict(n=len(gg), spearman=r, p=p)
    out["Spearman of feature with excess fwd return, by horizon"] = pd.DataFrame(res).T
    # top vs bottom quintile per horizon
    tb = {}
    for H in (1, 2, 3, 5):
        g = reg[reg.H == H].dropna(subset=["cl"]).copy()
        g["q"] = pd.qcut(g.cl, 3, labels=False)
        for q in range(3):
            s = g[g.q == q].ex
            tb[(H, q)] = dict(n=len(s), mean_ex_pct=s.mean()*100, t=s.mean()/(s.std()/np.sqrt(len(s))))
    out["by horizon and close-loc tercile"] = pd.DataFrame(tb).T
    # dayret quintiles at H1, H3
    for H in (1, 3):
        g = reg[reg.H == H].copy()
        g["q"] = pd.qcut(g.dayret, 5, labels=False)
        out[f"H{H} by day-return quintile"] = g.groupby("q").apply(summ)
    # all regimes comparison H1
    a1 = df[df.H == 1].dropna(subset=["cl"])
    out["H1 corr cl vs ex by regime"] = a1.groupby(["tr", "ag"]).apply(lambda g: pd.Series(dict(n=len(g), corr=g.cl.corr(g.ex))))
    return out

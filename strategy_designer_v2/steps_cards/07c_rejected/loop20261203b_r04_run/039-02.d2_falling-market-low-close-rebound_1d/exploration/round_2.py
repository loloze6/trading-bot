def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            rng = (b["high"] - b["low"]).astype(float)
            b["cl"] = np.where(rng > 0, (c - b["low"]) / rng, np.nan)
            b["ret1d"] = c / c.shift(1) - 1
            b["rngpct"] = rng / c
            # range relative to the coin's own past 20-day median range (known at close)
            b["rngrel"] = b["rngpct"] / b["rngpct"].rolling(20, min_periods=10).median()
            b["f1"] = c.shift(-1) / c - 1
            b["f2"] = c.shift(-2) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["reg"] = b["regime_trend"].astype(str) + "_" + b["regime_agitation"].astype(str)
            b["fc"] = b["forecast"].astype(float)
            b["alloc"] = b["postRebalance_current_allocation"].astype(float)
            b["gain"] = b["alloc"] * b["f1"]
            b["bookret"] = b["postRebalance_total_value"].astype(float).shift(-1) / b["postRebalance_total_value"].astype(float) - 1
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    drift1 = df.groupby("coin")["f1"].mean()
    df["x1"] = df["f1"] - df["coin"].map(drift1)
    fa = df[df["reg"] == "falling_agitated"].dropna(subset=["cl","x1"]).copy()
    out = {}
    # forecast vs close location consistency
    fa_f = fa.dropna(subset=["fc"])
    out["forecast vs cl: spearman, share fc>0 when cl<0.5, share fc<0 when cl>0.5"] = pd.Series({
        "rho": stats.spearmanr(fa_f.cl, fa_f.fc).correlation,
        "pos_when_low": (fa_f[fa_f.cl<0.5].fc>0).mean(),
        "neg_when_high": (fa_f[fa_f.cl>0.5].fc<0).mean(),
        "rho_fc_x1": stats.spearmanr(fa_f.fc, fa_f.x1).correlation,
        "n": len(fa_f)}).round(3)
    # book: gross gain vs fees in explore half
    out["book explore: mean gross gain/bar, mean book return/bar, mean |alloc change|"] = pd.Series({
        "gross": fa["gain"].mean(), "book": fa["bookret"].mean(),
        "turn": fa["allocation_change"].abs().mean() if "allocation_change" in fa else np.nan,
        "gain_long": fa[fa.alloc>0]["gain"].mean(), "gain_short": fa[fa.alloc<0]["gain"].mean(),
        "n_long": (fa.alloc>0).sum(), "n_short": (fa.alloc<0).sum()}).round(5)
    # graded low-close score (1-cl), weighted by relative range: day-clustered t
    def dayt(g, col):
        s = g.groupby("day")[col].sum()
        return s.mean() / (s.std(ddof=1)/np.sqrt(len(s))), len(s)
    fa["rngw"] = pd.qcut(fa["rngrel"], 3, labels=["narrow","mid","wide"])
    res = {}
    for k, g in fa.dropna(subset=["rngw"]).groupby("rngw"):
        g = g.copy(); g["sig"] = (0.5 - g.cl) * 2 * g.x1
        t, n = dayt(g, "sig")
        lo = g[g.cl<1/3].x1; hi = g[g.cl>2/3].x1
        res[k] = [len(g), round(stats.spearmanr(g.cl,g.x1).correlation,3), round(lo.mean(),4), round(hi.mean(),4),
                  round(stats.ttest_ind(lo,hi,equal_var=False).statistic,2), round(t,2), n]
    out["by relative range: n, rho, lowclose x1, highclose x1, welch t, daysum t, days"] = pd.DataFrame(res, index=["n","rho","lo","hi","t_w","t_day","days"]).T
    # long side only: low-close graded on long side (cl<0.5), wide vs not
    L = fa[fa.cl < 0.5].copy()
    L["depth"] = 0.5 - L.cl
    L["wide"] = L.rngrel > L.rngrel.median()
    lr = {}
    for k, g in L.dropna(subset=["rngrel"]).groupby("wide"):
        g = g.copy(); g["sig"] = g.x1
        t, n = dayt(g, "sig")
        lr[str(k)] = [len(g), round(g.x1.mean(),4), round(g.f1.mean(),4), round(t,2), round(stats.spearmanr(g.depth,g.x1).correlation,3)]
    out["long side cl<0.5, wide range vs not: n, mean x1, mean f1, day t, rho depth"] = pd.DataFrame(lr, index=["n","x1","f1","t","rho"]).T
    # wide x low close by year and by coin
    W = fa[(fa.rngrel > fa.rngrel.quantile(0.5)) & (fa.cl < 1/3)]
    out["wide & low close by year"] = W.groupby("year")["x1"].agg(["mean","count"]).round(4)
    out["wide & low close by coin"] = W.groupby("coin")["x1"].agg(["mean","count"]).round(4)
    out["wide & low close x2 (2-day) mean,count"] = pd.Series({"x2mean": (W.f2 - 2*W.coin.map(drift1)).mean(), "n": W.f2.notna().sum()}).round(4)
    # low close after down day, graded by fall size
    D = fa[(fa.ret1d < 0)].dropna(subset=["ret1d"]).copy()
    D["drop_q"] = pd.qcut(D.ret1d, 3, labels=["big","mid","small"])
    out["down days: x1 by fall size x close tercile"] = D.pivot_table(index="drop_q", columns=pd.cut(D.cl,[-0.01,1/3,2/3,1.01],labels=["low","mid","high"]), values="x1", aggfunc=["mean","count"]).round(4)
    # window-level: rho per window
    wr = {}
    for w, g in fa.groupby("win"):
        if len(g) >= 15:
            wr[w] = [len(g), round(stats.spearmanr(g.cl,g.x1).correlation,3)]
    out["by window rho"] = pd.DataFrame(wr, index=["n","rho"]).T
    return out

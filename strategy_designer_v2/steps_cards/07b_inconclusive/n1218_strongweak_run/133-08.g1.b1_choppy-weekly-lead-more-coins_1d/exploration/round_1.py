def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            oc = [c for c in b.columns if c.startswith("other_close_")]
            lc = np.log(b["close"].astype(float))
            lo = np.log(b[oc].astype(float))
            n = len(b)
            for L in [3, 7, 14, 28]:
                gap = (lc - lc.shift(L)) - (lo - lo.shift(L)).mean(axis=1)
                for H in [1, 3, 7, 14, 28]:
                    fwd = (lc.shift(-H) - lc) - (lo.shift(-H) - lo).mean(axis=1)
                    for p in range(0, n, H):
                        if p + H >= n: break
                        g, f = gap.iloc[p], fwd.iloc[p]
                        if pd.isna(g) or pd.isna(f): continue
                        rows.append(dict(coin=coin, w=w, L=L, H=H, gap=g, fwd=f,
                                         tr=b["regime_trend"].iloc[p], ag=b["regime_agitation"].iloc[p],
                                         yr=pd.Timestamp(b["timestamp"].iloc[p]).year,
                                         day=str(b["timestamp"].iloc[p])[:10]))
    d = pd.DataFrame(rows)
    d["sc"] = -np.sign(d["gap"]) * d["fwd"]  # fade payoff
    def summ(x):
        dd = x.groupby("day")["sc"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        c = np.corrcoef(x["gap"], x["fwd"])[0, 1] if len(x) > 3 else np.nan
        return pd.Series(dict(n=len(x), days=len(dd), mean_fade=x["sc"].mean(), t_days=t, corr=c))
    out = {}
    out["LxH by trend"] = d.groupby(["tr", "L", "H"]).apply(summ).reset_index().query("tr!='unknown'").pipe(
        lambda x: x[(x.L == 7) | (x.H == 7)])
    c7 = d[(d.L == 7) & (d.H == 7)]
    ch = c7[c7.tr == "choppy"]
    out["choppy 7/7 by agitation"] = ch.groupby("ag").apply(summ)
    ch = ch.copy(); ch["side"] = np.where(ch.gap > 0, "leader(short)", "laggard(long)")
    out["choppy 7/7 by side"] = ch.groupby("side").apply(summ)
    ch["q"] = pd.qcut(ch.gap.abs(), 4, labels=["q1", "q2", "q3", "q4"])
    out["choppy 7/7 by |gap| quartile"] = ch.groupby("q").apply(summ)
    out["choppy 7/7 by year"] = ch.groupby("yr").apply(summ)
    out["choppy 7/7 by coin"] = ch.groupby("coin").apply(summ)
    out["all trends 7/7 by side x trend"] = c7.assign(side=np.where(c7.gap > 0, "lead", "lag")).groupby(["tr", "side"]).apply(summ)
    return out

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
                d = dict(coin=coin, w=w, t=t, pos=t, ret28=ret28,
                         ls=ls, gs=gs, ndown=(win < 0).sum(),
                         ag=b["regime_agitation"].iat[t], tr=b["regime_trend"].iat[t],
                         day=str(b["timestamp"].iat[t])[:10],
                         year=str(b["timestamp"].iat[t])[:4])
                for h in (3, 7, 14, 28):
                    d[f"f{h}"] = c[t+h]/c[t]-1 if t+h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    df["steady"] = np.where(df.ret28 < 0, df.ls, df.gs)  # steadiness on the move's side
    df["dir"] = np.sign(df.ret28)
    out = {}
    res = []
    for h in (3, 7, 14, 28):
        g = df[df.pos % h == 0].dropna(subset=[f"f{h}", "steady"]).copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g.coin.map(drift)
        g["cont"] = g.dir * g.ex   # continuation in the move's direction
        for ag in ("agitated", "calm", "all"):
            for side in (-1, 1):
                s = g[(g.dir == side) & ((g.ag == ag) if ag != "all" else True)]
                if len(s) < 15: continue
                sl = stats.linregress(s.steady, s.cont)
                hi = s[s.steady >= s.steady.median()].cont; lo = s[s.steady < s.steady.median()].cont
                res.append(dict(h=h, ag=ag, side="fall" if side < 0 else "rise", n=len(s),
                                mean_cont=s.cont.mean(), t_cont=stats.ttest_1samp(s.cont, 0).statistic,
                                slope_t=sl.slope/sl.stderr, hi_minus_lo=hi.mean()-lo.mean(),
                                t_hl=stats.ttest_ind(hi, lo, equal_var=False).statistic,
                                corr_ret28=stats.spearmanr(s.ret28, s.ex).correlation))
    out["by horizon, regime, side"] = pd.DataFrame(res).round(4)
    g = df[df.pos % 14 == 0].dropna(subset=["f14", "steady"]).copy()
    drift = g.groupby("coin")["f14"].mean()
    g["ex"] = g.f14 - g.coin.map(drift)
    fa = g[(g.dir < 0) & (g.ag == "agitated")]
    out["falls agitated by trend"] = fa.groupby("tr").agg(n=("ex", "size"), ex=("ex", "mean"),
        steady_corr=("ex", lambda x: stats.spearmanr(fa.loc[x.index, "steady"], x).correlation))
    out["falls agitated by coin"] = fa.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"))
    out["falls agitated by year"] = fa.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"))
    fa = fa.copy(); fa["q"] = pd.qcut(fa.steady, 4, labels=False, duplicates="drop")
    out["falls agitated steady quartile"] = fa.groupby("q").agg(n=("ex", "size"), ex=("ex", "mean"), ret28=("ret28", "mean"))
    fa["rq"] = pd.qcut(fa.ret28, 4, labels=False, duplicates="drop")
    out["falls agitated ret28 quartile"] = fa.groupby("rq").agg(n=("ex", "size"), ex=("ex", "mean"), ret28=("ret28", "mean"))
    return out

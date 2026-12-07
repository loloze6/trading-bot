def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    grid = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            cs = df["close"].astype(float)
            c = cs.values
            n = len(c)
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(df["timestamp"]).dt.floor("D").values
            r20 = (cs / cs.shift(20) - 1).values
            m = (cs / cs.shift(20) - 1).abs().rolling(120, min_periods=40).mean().values
            p60 = cs.shift(1).rolling(60, min_periods=60).max().values
            for t in range(1, n):
                # age: bars since a prior close at or above this close (capped at window start)
                j = t - 1
                while j >= 0 and c[j] < c[t]:
                    j -= 1
                age = t - j if j >= 0 else t + 1000
                bo60 = (not np.isnan(p60[t])) and c[t] > p60[t]
                for h in (5, 10, 20):
                    if t + h >= n:
                        continue
                    fr = c[t + h] / c[t] - 1
                    fell = (c[t + 1:t + h + 1].min() < p60[t]) if bo60 else np.nan
                    rows.append(dict(coin=coin, w=w, t=t, h=h, cell=t // h, rc=bool(rc[t]), day=ts[t],
                                     bo60=bo60, age=age, r20=r20[t], m=m[t], fr=fr, fell=fell))
            for h in (5, 10, 20):
                for t in range(0, n - h, h):
                    if rc[t]:
                        grid.append(dict(coin=coin, w=w, h=h, fr=c[t + h] / c[t] - 1))
    R = pd.DataFrame(rows)
    G = pd.DataFrame(grid)
    bench = G.groupby(["coin", "h"])["fr"].mean().rename("bench")
    R = R.join(bench, on=["coin", "h"])
    R["ex"] = R["fr"] - R["bench"]
    R["runz"] = R["r20"] / R["m"]
    out = {}
    out["rc grid mean by h"] = G.groupby("h")["fr"].agg(["mean", "std", "count"])

    def summ(sub):
        sub = sub.dropna(subset=["ex"])
        if len(sub) < 3:
            return pd.Series(dict(n=len(sub), days=np.nan, mean_tot=np.nan, mean_ex=np.nan, t=np.nan, fell=np.nan))
        d = sub.groupby("day")["ex"].sum()
        tt = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 and d.std(ddof=1) > 0 else np.nan
        return pd.Series(dict(n=len(sub), days=len(d), mean_tot=sub["fr"].mean(), mean_ex=sub["ex"].mean(), t=tt,
                              fell=pd.to_numeric(sub["fell"], errors="coerce").mean()))

    def first(df):
        return df.sort_values("t").groupby(["coin", "w", "h", "cell"]).head(1)

    # all rc days on grid (first per cell) vs breakouts
    allrc = first(R[R.rc])
    bo = first(R[R.rc & (R.bo60 == True)])
    nonbo = first(R[R.rc & (R.bo60 != True)])
    tab = {}
    for h in (5, 10, 20):
        tab[("bo60", h)] = summ(bo[bo.h == h])
        tab[("rc not bo", h)] = summ(nonbo[nonbo.h == h])
    out["rc: breakouts vs other days"] = pd.DataFrame(tab).T
    out_rc = first(R[(~R.rc) & (R.bo60 == True)])
    out["bo60 outside rc"] = pd.DataFrame({h: summ(out_rc[out_rc.h == h]) for h in (5, 10, 20)}).T

    g = {}
    for h in (5, 10, 20):
        s = bo[bo.h == h].dropna(subset=["runz"])
        s = s.assign(q=pd.qcut(s["runz"].rank(method="first"), 3, labels=["low", "mid", "high"]))
        for q, ss in s.groupby("q", observed=True):
            r = summ(ss); r["med_runz"] = ss["runz"].median(); g[(h, "run", q)] = r
        s = s.assign(qa=pd.qcut(s["age"].rank(method="first"), 3, labels=["young", "mid", "old"]))
        for q, ss in s.groupby("qa", observed=True):
            r = summ(ss); r["med_age"] = ss["age"].median(); g[(h, "age", q)] = r
    out["bo60 rc by runup and peak age"] = pd.DataFrame(g).T
    sp = {}
    for h in (5, 10, 20):
        s = bo[bo.h == h].dropna(subset=["runz", "ex"])
        a = stats.spearmanr(s["runz"], s["ex"]); b = stats.spearmanr(s["age"], s["ex"])
        sp[h] = dict(n=len(s), rho_runz=a.correlation, p_runz=a.pvalue, rho_age=b.correlation, p_age=b.pvalue)
    out["spearman in rc breakouts"] = pd.DataFrame(sp).T
    # all rc days: graded by age (how long since close was this high), any day
    g2 = {}
    for h in (10, 20):
        s = allrc[allrc.h == h].copy()
        s["ab"] = pd.cut(s["age"], [0, 1, 5, 20, 60, 100000], labels=["1", "2-5", "6-20", "21-60", ">60"])
        for q, ss in s.groupby("ab", observed=True):
            g2[(h, q)] = summ(ss)
    out["rc all days by age of level"] = pd.DataFrame(g2).T
    s = bo[bo.h == 10]
    out["bo60 rc h10 by coin"] = s.groupby("coin").apply(summ)
    out["bo60 rc h10 by year"] = s.assign(y=pd.to_datetime(s["day"]).dt.year).groupby("y").apply(summ)
    return out

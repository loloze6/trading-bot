def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    grid = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(df["timestamp"]).dt.floor("D").values
            # prior max over all earlier bars in window and its age; prior 60 max
            for t in range(30, n):
                prior = c[:t]
                pm = prior.max()
                age = t - int(np.argmax(prior[::-1] == pm)) - 1  # bars since last time at max... compute properly
                idx = t - 1 - int(np.argmax(prior[::-1] == pm))
                age = t - idx
                p60 = c[max(0, t-60):t].max()
                r20 = c[t]/c[t-20]-1 if t >= 20 else np.nan
                m = np.nanmean(np.abs(c[max(20, t-120):t+1]/c[max(0, t-120)-0:t+1-20][:len(c[max(20, t-120):t+1])]-1)) if t >= 40 else np.nan
                for h in (5, 10, 20):
                    fr = c[t+h]/c[t]-1 if t+h < n else np.nan
                    rows.append(dict(coin=coin, w=w, t=t, h=h, cell=t//h, rc=rc[t], day=ts[t],
                                     bo60=(t >= 60 and c[t] > p60), boall=c[t] > pm, age=age,
                                     r20=r20, m=m, fr=fr))
            for h in (5, 10, 20):
                for t in range(0, n-h, h):
                    if rc[t]:
                        grid.append(dict(coin=coin, h=h, fr=c[t+h]/c[t]-1))
    R = pd.DataFrame(rows).dropna(subset=["fr"])
    G = pd.DataFrame(grid)
    bench = G.groupby(["coin", "h"])["fr"].mean().rename("bench")
    R = R.join(bench, on=["coin", "h"])
    R["ex"] = R["fr"] - R["bench"]
    out = {}
    out["rc grid mean by h"] = G.groupby("h")["fr"].agg(["mean", "count"])
    def summ(sub):
        if len(sub) < 3:
            return pd.Series(dict(n=len(sub), days=0, mean_tot=np.nan, mean_ex=np.nan, t=np.nan))
        d = sub.groupby("day")["ex"].sum()
        tt = d.mean()/(d.std(ddof=1)/np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series(dict(n=len(sub), days=len(d), mean_tot=sub["fr"].mean(), mean_ex=sub["ex"].mean(), t=tt))
    def cases(df, flag):
        s = df[df["rc"] & df[flag]]
        return s.sort_values("t").groupby(["coin", "w", "h", "cell"]).head(1)
    res = {}
    for flag in ("bo60", "boall"):
        cs = cases(R, flag)
        for h in (5, 10, 20):
            res[(flag, h)] = summ(cs[cs.h == h])
    out["breakouts in rc by horizon"] = pd.DataFrame(res).T
    cs = cases(R, "bo60")
    cs = cs.copy()
    cs["runz"] = cs["r20"]/cs["m"]
    g = {}
    for h in (5, 10, 20):
        s = cs[cs.h == h].dropna(subset=["runz"])
        s = s.assign(q=pd.qcut(s["runz"], 3, labels=["low", "mid", "high"]))
        for q, ss in s.groupby("q", observed=True):
            g[(h, "run", q)] = summ(ss)
        s = s.assign(qa=pd.qcut(s["age"].rank(method="first"), 3, labels=["young", "mid", "old"]))
        for q, ss in s.groupby("qa", observed=True):
            g[(h, "age", q)] = summ(ss)
            g[(h, "age", q)]["med_age"] = ss["age"].median()
    out["bo60 rc by runup and peak age"] = pd.DataFrame(g).T
    s = cs[cs.h == 10].dropna(subset=["runz"])
    out["h10 spearman runz/ex"] = str(stats.spearmanr(s["runz"], s["ex"]))
    out["h10 spearman age/ex"] = str(stats.spearmanr(s["age"], s["ex"]))
    # non-rc breakouts for comparison
    nb = R[(~R["rc"]) & R["bo60"]].sort_values("t").groupby(["coin", "w", "h", "cell"]).head(1)
    out["bo60 outside rc"] = pd.DataFrame({h: summ(nb[nb.h == h]) for h in (5, 10, 20)}).T
    out["bo60 rc h10 by coin"] = cs[cs.h == 10].groupby("coin").apply(summ)
    out["bo60 rc h10 by window"] = cs[cs.h == 10].groupby("w").apply(summ)
    # falling back below old peak share at h10
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows, grid = [], []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            cs = df["close"].astype(float); c = cs.values; n = len(c)
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(df["timestamp"]).dt.floor("D").values
            r20 = (cs / cs.shift(20) - 1).values
            m = (cs / cs.shift(20) - 1).abs().rolling(120, min_periods=40).mean().values
            r5 = (cs / cs.shift(5) - 1).values
            pp = pd.to_numeric(df.get("debug_info.components.clearance.post_pipeline_value"), errors="coerce").values
            for t in range(60, n):
                win = c[t-60:t]
                p60 = win.max()
                if not (c[t] > p60):
                    continue
                pk = t - 60 + int(np.argmax(win))
                peak_age = t - pk
                margin = c[t] / p60 - 1
                for h in (5, 10, 20):
                    if t + h >= n:
                        continue
                    rows.append(dict(coin=coin, w=w, t=t, h=h, cell=t // h, rc=bool(rc[t]), day=ts[t],
                                     peak_age=peak_age, margin=margin, runz=r20[t] / m[t], r5=r5[t],
                                     pp=pp[t], fr=c[t+h] / c[t] - 1,
                                     fell=float(c[t+1:t+h+1].min() < p60)))
            for h in (5, 10, 20):
                for t in range(0, n - h, h):
                    if rc[t]:
                        grid.append(dict(coin=coin, h=h, fr=c[t+h] / c[t] - 1))
    R = pd.DataFrame(rows)
    bench = pd.DataFrame(grid).groupby(["coin", "h"])["fr"].mean().rename("bench")
    R = R.join(bench, on=["coin", "h"]); R["ex"] = R["fr"] - R["bench"]
    R = R[R.rc].sort_values("t").groupby(["coin", "w", "h", "cell"]).head(1).dropna(subset=["ex"])

    def summ(sub):
        if len(sub) < 3:
            return pd.Series(dict(n=len(sub)))
        d = sub.groupby("day")["ex"].sum()
        tt = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series(dict(n=len(sub), days=len(d), mean_tot=sub["fr"].mean(), mean_ex=sub["ex"].mean(),
                              t=tt, fell=sub["fell"].mean()))
    out = {}
    g = {}
    for h in (5, 10, 20):
        s = R[R.h == h]
        g[(h, "runz<1 (forecast>0)")] = summ(s[s.runz < 1])
        g[(h, "runz>=1 (forecast 0)")] = summ(s[s.runz >= 1])
        g[(h, "pp>0")] = summ(s[s.pp > 0])
        s = s.assign(qa=pd.qcut(s["peak_age"].rank(method="first"), 3, labels=["recent", "mid", "old"]))
        for q, ss in s.groupby("qa", observed=True):
            r = summ(ss); r["med_peak_age"] = ss["peak_age"].median(); g[(h, "peak " + q)] = r
        s = s.assign(qm=pd.qcut(s["margin"].rank(method="first"), 3, labels=["thin", "mid", "wide"]))
        for q, ss in s.groupby("qm", observed=True):
            r = summ(ss); r["med_margin"] = ss["margin"].median(); g[(h, "margin " + q)] = r
    out["rc breakouts split"] = pd.DataFrame(g).T
    sp = {}
    for h in (5, 10, 20):
        s = R[R.h == h].dropna(subset=["runz"])
        for v in ("runz", "peak_age", "margin", "r5"):
            a = stats.spearmanr(s[v], s["ex"])
            sp[(h, v)] = dict(n=len(s), rho=a.correlation, p=a.pvalue)
    out["spearman vs excess"] = pd.DataFrame(sp).T
    out["share runz<1 by h"] = R.groupby("h")["runz"].apply(lambda x: (x < 1).mean())
    return out

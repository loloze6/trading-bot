def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # drift per coin: mean 20-bar grid return over all windows
    drift = {}
    for c, ws in bars.items():
        rs = []
        for w, b in ws.items():
            cl = b["close"].values
            for i in range(0, len(cl) - 20, 20):
                rs.append(cl[i+20]/cl[i]-1)
        drift[c] = np.mean(rs) if rs else np.nan
    rows = []
    fc_rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values.astype(float)
            r = pd.Series(cl).pct_change()
            sd = r.rolling(20).std()
            n = len(cl)
            for t in range(3, n):
                if not (sd.iloc[t-2] > 0): continue
                F = -r.iloc[t-2]/sd.iloc[t-2]
                if F < 2: continue
                if not (cl[t-1] < cl[t-2] and cl[t] < cl[t-2]): continue
                D = (cl[t-2]-cl[t])/cl[t-2]/sd.iloc[t-2]
                fwd = cl[t+20]/cl[t]-1 if t+20 < n else np.nan
                rows.append(dict(coin=c, win=w, cell=t//20, t=t, F=F, D=D, ratio=F/(1+D),
                                 trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                                 fc=b["forecast"].iloc[t], ex=-(fwd-drift[c]) if fwd==fwd else np.nan,
                                 year=pd.Timestamp(b["timestamp"].iloc[t]).year))
            # forecast signals
            f = b["forecast"].values
            for t in range(1, n):
                if f[t] < 0 and f[t-1] == 0:
                    fc_rows.append(abs(f[t]))
    df = pd.DataFrame(rows)
    df = df.dropna(subset=["ex"])
    out["forecast_abs_at_entries"] = pd.Series(fc_rows).describe()
    out["forecast_abs_value_counts"] = pd.Series(np.round(fc_rows,1)).value_counts().head(10)
    # non-overlapping: first per coin/win/cell
    nd = df.sort_values("t").groupby(["coin","win","cell"]).first().reset_index()
    nd["reg"] = nd["trend"]+" "+nd["agit"]
    def summ(g):
        x = g["ex"]
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>2 else np.nan,
                              hit=(x>0).mean()))
    out["by_regime"] = nd.groupby("reg").apply(summ)
    out["by_trend"] = nd.groupby("trend").apply(summ)
    out["by_agit"] = nd.groupby("agit").apply(summ)
    out["all"] = summ(nd)
    fc = nd[(nd.trend=="falling")&(nd.agit=="calm")].copy()
    out["fc_by_coin"] = fc.groupby("coin").apply(summ)
    out["fc_by_year"] = fc.groupby("year").apply(summ)
    for nm, sub in [("fc", fc), ("falling", nd[nd.trend=="falling"]), ("all", nd)]:
        sub = sub.copy()
        res = {}
        for v in ["ratio","F","D"]:
            q = sub[v] > sub[v].median()
            hi, lo = sub.loc[q,"ex"], sub.loc[~q,"ex"]
            res[v] = dict(hi=hi.mean(), lo=lo.mean(), diff=hi.mean()-lo.mean(),
                          welch_t=stats.ttest_ind(hi, lo, equal_var=False).statistic if len(hi)>1 and len(lo)>1 else np.nan,
                          spearman=stats.spearmanr(sub[v], sub["ex"]).correlation)
        out["grading_"+nm] = pd.DataFrame(res).T
    return out

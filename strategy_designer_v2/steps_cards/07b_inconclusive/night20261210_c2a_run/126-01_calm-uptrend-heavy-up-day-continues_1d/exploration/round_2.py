def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values; v = b["volume"].astype(float).values
            n = len(b)
            vm = pd.Series(v).shift(1).rolling(30).mean().values
            ts = pd.to_datetime(b["timestamp"])
            fc = b["forecast"].astype(float).fillna(0).values
            hi = b["high"].astype(float).values; lo = b["low"].astype(float).values
            for i in range(n):
                rows.append(dict(coin=coin, win=w, i=i, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                 up=(i>0 and c[i]>c[i-1]), vr=v[i]/vm[i] if (vm[i]==vm[i] and vm[i]>0) else np.nan,
                                 r1=c[i]/c[i-1]-1 if i>0 else np.nan, fc=fc[i],
                                 clpos=(c[i]-lo[i])/(hi[i]-lo[i]) if hi[i]>lo[i] else np.nan,
                                 rc=(b["regime_trend"].iloc[i]=="rising") and (b["regime_agitation"].iloc[i]=="calm"),
                                 f5=(c[i+5]/c[i]-1 if i+5<n else np.nan)))
    df = pd.DataFrame(rows)
    drift = df[df.i % 5 == 0].groupby("coin").f5.mean()
    def cases(mask):
        d = df[mask & df.f5.notna()].copy()
        d["cell"] = d.i // 5
        d = d.groupby(["coin","win","cell"]).head(1)
        d["ex"] = d.f5 - d.coin.map(drift)
        return d
    def ct(d):
        if len(d) < 3: return pd.Series(dict(n=len(d), mean=d.ex.mean() if len(d) else np.nan))
        dev = (d.ex - d.ex.mean()).groupby(d.day).sum(); D = len(dev)
        se = np.sqrt((dev**2).sum()*D/(D-1))/len(d)
        return pd.Series(dict(n=len(d), days=D, mean=d.ex.mean(), median=d.ex.median(), t=d.ex.mean()/se))
    out = {}
    base = df.rc & df.up & df.vr.notna()
    heavy = base & (df.vr > 1)
    g = {}
    g["heavy_all"] = ct(cases(heavy))
    g["heavy_ex_w4"] = ct(cases(heavy & (df.win != "w4")))
    g["heavy_ex_ETH"] = ct(cases(heavy & (df.coin != "ETHUSD")))
    g["rc_all"] = ct(cases(df.rc))
    g["rc_all_ex_w4"] = ct(cases(df.rc & (df.win != "w4")))
    q = df.loc[base, "r1"].quantile([0.5, 0.75]).values
    g["up_r1_top25"] = ct(cases(base & (df.r1 > q[1])))
    g["up_r1_top25_ex_w4"] = ct(cases(base & (df.r1 > q[1]) & (df.win != "w4")))
    g["up_r1_top25_heavy"] = ct(cases(base & (df.r1 > q[1]) & (df.vr > 1)))
    g["up_r1_top25_heavy_ex_w4"] = ct(cases(base & (df.r1 > q[1]) & (df.vr > 1) & (df.win != "w4")))
    g["up_r1_bottom50"] = ct(cases(base & (df.r1 <= q[0])))
    g["heavy_clpos_top"] = ct(cases(heavy & (df.clpos > 0.7)))
    g["heavy_clpos_low"] = ct(cases(heavy & (df.clpos <= 0.7)))
    out["groups_h5_clustered"] = pd.DataFrame(g).T
    # step-5 like cases: forecast>0 bars
    fcase = cases(df.fc > 0)
    out["fc_cases_by_window"] = fcase.groupby("win").ex.agg(["count","mean"])
    out["fc_cases_by_coin"] = fcase.groupby("coin").ex.agg(["count","mean"])
    out["fc_all"] = ct(fcase); out["fc_ex_w4"] = ct(fcase[fcase.win != "w4"])
    fcase["fq"] = pd.qcut(fcase.fc.rank(method="first"), 3, labels=["lo","mid","hi"])
    out["fc_terciles"] = fcase.groupby("fq").ex.agg(["count","mean","median"])
    out["fc_terciles_ex_w4"] = fcase[fcase.win != "w4"].groupby("fq").ex.agg(["count","mean","median"])
    d = cases(base)
    out["spearman_r1_ex_up"] = float(stats.spearmanr(d.r1, d.ex).correlation)
    out["spearman_r1_ex_up_ex_w4"] = float(stats.spearmanr(d[d.win!="w4"].r1, d[d.win!="w4"].ex).correlation)
    out["spearman_vr_ex_up_ex_w4"] = float(stats.spearmanr(d[d.win!="w4"].vr, d[d.win!="w4"].ex).correlation)
    out["r1q_quartiles_ex_w4"] = d[d.win!="w4"].groupby(pd.qcut(d[d.win!="w4"].r1, 4, labels=False)).ex.agg(["count","mean","median"])
    return out

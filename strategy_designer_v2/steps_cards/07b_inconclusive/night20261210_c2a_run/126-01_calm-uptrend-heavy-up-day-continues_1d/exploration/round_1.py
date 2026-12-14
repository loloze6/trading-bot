def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values; v = b["volume"].astype(float).values
            n = len(b)
            vm = pd.Series(v).shift(1).rolling(30).mean().values
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                rows.append(dict(coin=coin, win=w, i=i, n=n, year=ts.iloc[i].year,
                                 up=(i>0 and c[i]>c[i-1]), vr=v[i]/vm[i] if vm[i]>0 else np.nan,
                                 r1=c[i]/c[i-1]-1 if i>0 else np.nan,
                                 rc=(b["regime_trend"].iloc[i]=="rising") and (b["regime_agitation"].iloc[i]=="calm"),
                                 **{f"f{h}": (c[i+h]/c[i]-1 if i+h<n else np.nan) for h in (1,3,5,10)}))
    df = pd.DataFrame(rows)
    for h in (1,3,5,10):
        g = df[(df.i % h == 0)]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    out = {}
    def cases(mask, h):
        d = df[mask & df[f"f{h}"].notna()].copy()
        d["cell"] = d.i // h
        d = d.groupby(["coin","win","cell"]).head(1)
        d["ex"] = d[f"f{h}"] - d.coin.map(drift[h])
        return d
    def summ(d):
        if len(d) < 3: return pd.Series(dict(n=len(d)))
        t = stats.ttest_1samp(d.ex, 0).statistic
        return pd.Series(dict(n=len(d), mean_ex=d.ex.mean(), total=d.ex.mean()+0, t=t))
    base = df.rc & df.up
    heavy = base & (df.vr > 1); light = base & (df.vr <= 1)
    res = {}
    for h in (1,3,5,10):
        for nm, m in [("heavy", heavy), ("light", light), ("rc_all", df.rc), ("rc_down", df.rc & ~df.up & (df.i>0))]:
            res[f"{nm}_h{h}"] = summ(cases(m, h))
    out["by_group_horizon"] = pd.DataFrame(res).T
    d5 = cases(base & df.vr.notna(), 5)
    d5["vrbin"] = pd.cut(d5.vr, [0, 0.7, 1, 1.3, 1.7, 2.5, 100])
    out["up_days_by_vr_h5"] = d5.groupby("vrbin").ex.agg(["count","mean","median"])
    d5["r1bin"] = pd.qcut(d5.r1, 4)
    out["up_days_by_r1_vr_h5"] = d5.groupby(["r1bin", d5.vr>1]).ex.agg(["count","mean"])
    dh = cases(heavy, 5)
    out["heavy_by_coin"] = dh.groupby("coin").ex.agg(["count","mean"])
    out["heavy_by_year"] = dh.groupby("year").ex.agg(["count","mean"])
    out["heavy_by_window"] = dh.groupby("win").ex.agg(["count","mean"])
    out["heavy_spearman_vr_ex"] = float(stats.spearmanr(dh.vr, dh.ex).correlation)
    d10 = cases(base & df.vr.notna(), 10); d10["vrbin"] = pd.cut(d10.vr, [0,1,1.5,2.5,100])
    out["up_days_by_vr_h10"] = d10.groupby("vrbin").ex.agg(["count","mean","median"])
    return out

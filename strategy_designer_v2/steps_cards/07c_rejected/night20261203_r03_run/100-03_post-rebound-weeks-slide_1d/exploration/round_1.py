def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    horizons = {"d0_2":(0,2),"d0_5":(0,5),"d0_10":(0,10),"d0_20":(0,20),"d2_20":(2,20),"d2_10":(2,10),"d5_20":(5,20)}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            r = pd.Series(c).pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = (r / sd).values
            rc = ((b["regime_trend"]=="rising") & (b["regime_agitation"]=="calm")).values
            n = len(b)
            for i in range(n):
                d = {"coin":coin,"win":w,"i":i,"z":z[i],"rc":rc[i]}
                for k,(a,e) in horizons.items():
                    if i+e < n:
                        d[k] = c[i+e]/c[i+a]-1
                    else:
                        d[k] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    rcdf = df[df.rc].copy()
    out["rc bars by coin"] = rcdf.groupby("coin").size()
    # drift: mean over all rc bars (non-overlapping grid per horizon) and all bars
    res = []
    for k,(a,e) in horizons.items():
        h = e - a
        g = rcdf[(rcdf.i % max(h,1))==0].dropna(subset=[k,"z"])
        drift = g[k].mean()
        g = g.assign(ex=g[k]-drift)
        fall = g[g.z<0]
        # bins of z among falls
        big = fall[fall.z<=-1.5]; mid = fall[(fall.z>-1.5)&(fall.z<=-0.5)]; small = fall[fall.z>-0.5]
        up = g[g.z>0]
        rho, p = stats.spearmanr(fall.z, fall.ex) if len(fall)>5 else (np.nan,np.nan)
        def tt(x): return x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan
        res.append({"h":k,"n":len(g),"drift":drift,"n_big":len(big),"ex_big":big.ex.mean(),"t_big":tt(big.ex),
                    "n_mid":len(mid),"ex_mid":mid.ex.mean(),"ex_small":small.ex.mean(),"ex_up":up.ex.mean(),
                    "spearman_z_ex_falls":rho,"p":p})
    out["rc: excess return (long dir) by fall size, horizons"] = pd.DataFrame(res).set_index("h").round(4)
    # all-bars overlapping pooled for more power: big falls in rc, by coin, horizon 0_20 and 0_5
    big = rcdf[rcdf.z<=-1.5]
    drift20 = rcdf["d0_20"].mean(); drift5 = rcdf["d0_5"].mean(); drift2=rcdf["d0_2"].mean()
    out["rc big falls by coin (overlapping, excess long)"] = big.groupby("coin").agg(n=("z","size"),
        ex2=("d0_2", lambda x: x.mean()-drift2), ex5=("d0_5", lambda x: x.mean()-drift5),
        ex20=("d0_20", lambda x: x.mean()-drift20)).round(4)
    big = big.assign(year=None)
    # z decile among all rc bars, overlapping, forward 0_5 and 0_20 excess
    rcdf2 = rcdf.dropna(subset=["z"]).copy()
    rcdf2["zb"] = pd.cut(rcdf2.z, [-10,-2.5,-1.5,-1,-0.5,0,0.5,1,1.5,2.5,10])
    out["rc z bins: forward excess (overlapping)"] = rcdf2.groupby("zb").agg(n=("z","size"),
        ex1=("d0_2", lambda x: x.mean()-drift2), ex5=("d0_5", lambda x: x.mean()-drift5),
        ex20=("d0_20", lambda x: x.mean()-drift20), ex2_20=("d2_20", lambda x: x.mean()-rcdf["d2_20"].mean())).round(4)
    # by window for big falls
    out["rc big falls by window ex20"] = rcdf2[rcdf2.z<=-1.5].groupby("win").agg(n=("z","size"),
        ex20=("d0_20", lambda x: x.mean()-drift20)).round(4)
    return out

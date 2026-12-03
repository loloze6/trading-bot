def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    def lvr(df):
        v = df["volume"].astype(float)
        a = v.rolling(30).mean(); b = v.shift(30).rolling(30).mean()
        return np.log(a/b)
    rows = []
    for h in [5, 10, 20, 40]:
        for coin, wins in bars.items():
            # drift
            allr = []
            for w, df in wins.items():
                c = df["close"].astype(float).values
                idx = np.arange(0, len(c)-h, h)
                allr += list(c[idx+h]/c[idx]-1)
            drift = np.mean(allr) if allr else np.nan
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"].astype(float).values
                lr = lvr(df).values
                f = df["forecast"].astype(float).values
                ra = ((df["regime_trend"]=="rising")&(df["regime_agitation"]=="agitated")).values
                for i in range(0, len(c)-h, h):
                    if ra[i] and f[i] != 0:
                        rows.append(dict(h=h, coin=coin, w=w, ts=df["timestamp"].iloc[i], f=f[i], lvr=lr[i],
                                         ret=c[i+h]/c[i]-1, ex=c[i+h]/c[i]-1-drift,
                                         year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    res = []
    for h, g in d.groupby("h"):
        s = stats.linregress(g["f"], g["ex"])
        sh = g[g.f<0]; lo = g[g.f>0]
        res.append(dict(h=h, n=len(g), slope_t=s.slope/s.stderr, corr=s.rvalue,
                        short_n=len(sh), short_ex_mean=-sh.ex.mean(), short_t=-sh.ex.mean()/(sh.ex.std()/np.sqrt(len(sh))),
                        long_n=len(lo), long_ex_mean=lo.ex.mean(), long_t=lo.ex.mean()/(lo.ex.std()/np.sqrt(len(lo)))))
    out["by horizon"] = pd.DataFrame(res)
    g = d[d.h==20].copy()
    g["q"] = pd.qcut(g["f"], 5, labels=False)
    out["h20 forecast quintile"] = g.groupby("q").agg(n=("ex","size"), f=("f","mean"), lvr=("lvr","mean"), ex=("ex","mean"), ret=("ret","mean"))
    gl = g.dropna(subset=["lvr"]).copy()
    gl["q"] = pd.qcut(gl["lvr"], 5, labels=False)
    out["h20 raw lvr quintile"] = gl.groupby("q").agg(n=("ex","size"), lvr=("lvr","mean"), ex=("ex","mean"), ret=("ret","mean"))
    if len(gl) > 10:
        s = stats.linregress(-gl["lvr"], gl["ex"]); out["h20 slope t on -raw lvr"] = s.slope/s.stderr
        out["h20 n raw lvr"] = len(gl)
    def bys(col):
        r = []
        for k, x in g.groupby(col):
            t = np.nan
            if len(x) > 3 and x.f.std() > 0:
                s = stats.linregress(x.f, x.ex); t = s.slope/s.stderr
            sh = x[x.f<0]
            r.append(dict(key=k, n=len(x), slope_t=t, corr=np.corrcoef(x.f,x.ex)[0,1] if len(x)>2 else np.nan,
                          short_n=len(sh), short_ex=-sh.ex.mean() if len(sh) else np.nan))
        return pd.DataFrame(r)
    out["h20 by coin"] = bys("coin")
    out["h20 by year"] = bys("year")
    out["h20 by window"] = bys("w")
    return out

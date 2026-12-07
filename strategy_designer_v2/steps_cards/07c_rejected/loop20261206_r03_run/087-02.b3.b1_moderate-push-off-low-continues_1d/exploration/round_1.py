def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 10]
    # coin mean h-return over all windows (non-overlapping grid)
    drift = {}
    for c in bars:
        for h in H:
            vals = []
            for w, df in bars[c].items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    vals.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(vals) if vals else np.nan
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True)
            cl = df["close"]
            r = cl.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            low3 = cl.rolling(3).min()
            push = (cl - low3) / low3 / sd
            ret3 = (cl / cl.shift(3) - 1) / sd
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            for h in H:
                fwd = cl.shift(-h) / cl - 1
                for i in range(0, len(df) - h, h):
                    rows.append(dict(coin=c, win=w, h=h, ra=bool(ra.iloc[i]), push=push.iloc[i],
                                     r3=ret3.iloc[i], fwd=fwd.iloc[i], ex=fwd.iloc[i] - drift[(c, h)],
                                     usd=sd.iloc[i], year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows).dropna(subset=["push", "fwd"])
    d = d[d.ra]
    out = {}
    def summ(g):
        n = len(g); m = g.ex.mean(); s = g.ex.std()
        return pd.Series(dict(n=n, mean_ex=m, t=m / (s / np.sqrt(n)) if n > 1 else np.nan, mean_fwd=g.fwd.mean()))
    d["pb"] = pd.cut(d.push, [-0.01, 0.0001, 0.5, 1.0, 1.732, 2.5, 4, 99])
    out["by_push_bucket_h"] = d.groupby(["h", "pb"]).apply(summ).reset_index()
    d["rb"] = pd.cut(d.r3, [-99, -2, -1, 0, 1, 2, 3, 99])
    out["by_r3_bucket_h3_h5"] = d[d.h.isin([3, 5])].groupby(["h", "rb"]).apply(summ).reset_index()
    sub = d[(d.h == 3)]
    out["by_coin_h3_push_gt0"] = sub[sub.push > 0].groupby("coin").apply(summ)
    out["by_year_h3_push_gt0"] = sub[sub.push > 0].groupby("year").apply(summ)
    # slope of ex on push and r3 per horizon
    sl = []
    for h in H:
        g = d[d.h == h].dropna(subset=["r3"])
        for v in ["push", "r3"]:
            res = stats.linregress(g[v], g.ex / g.usd)
            sl.append(dict(h=h, var=v, slope=res.slope, t=res.slope / res.stderr, n=len(g)))
    out["slopes_scaled_ex"] = pd.DataFrame(sl)
    return out

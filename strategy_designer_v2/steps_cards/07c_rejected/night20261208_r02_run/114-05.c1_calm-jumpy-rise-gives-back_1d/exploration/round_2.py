def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [14, 21, 28]
    rows = []
    for coin, wins in bars.items():
        drift = {}
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                rs += [c[i + h] / c[i] - 1 for i in range(0, len(c) - h, h)]
            drift[h] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lr = np.log(c).diff()
            net = lr.rolling(28).sum()
            top3 = lr.rolling(28).apply(lambda x: np.sort(x)[-3:].clip(min=0).sum(), raw=True)
            bot3 = lr.rolling(28).apply(lambda x: (-np.sort(x)[:3]).clip(min=0).sum(), raw=True)
            su = np.where(net > 0, np.minimum(top3 / net, 1.0), np.nan)
            sd = np.where(net < 0, np.minimum(bot3 / (-net), 1.0), np.nan)
            n = len(df)
            for h in H:
                for off in [0, 7]:
                    for i in range(off, n - h, h):
                        if np.isnan(net.iloc[i]):
                            continue
                        fwd = c.iloc[i + h] / c.iloc[i] - 1
                        rows.append(dict(coin=coin, win=w, h=h, off=off, ts=df["timestamp"].iloc[i],
                                         year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                         ag=df["regime_agitation"].iloc[i], tr=df["regime_trend"].iloc[i],
                                         net=net.iloc[i], su=su[i], sd=sd[i], ex=fwd - drift[h]))
    d = pd.DataFrame(rows)

    def tmean(s, ts):
        s = s.reset_index(drop=True); ts = ts.reset_index(drop=True)
        n = len(s)
        if n < 3: return (n, np.nan, np.nan)
        m = s.mean()
        dev = (s - m).groupby(ts).sum()
        return (n, m, m / (np.sqrt((dev ** 2).sum()) / n))

    def slope(x, y, ts):
        k = pd.DataFrame({"x": x.values, "y": y.values, "ts": ts.values}).dropna()
        if len(k) < 12: return (len(k), np.nan, np.nan)
        xm = k.x - k.x.mean()
        b = (xm * (k.y - k.y.mean())).sum() / (xm ** 2).sum()
        e = k.y - k.y.mean() - b * xm
        se = np.sqrt(((xm * e).groupby(k.ts).sum() ** 2).sum()) / (xm ** 2).sum()
        return (len(k), b, b / se)

    out = {}
    res = []
    for off in [0, 7]:
        for h in H:
            for ag in ["calm", "agitated"]:
                s = d[(d.off == off) & (d.h == h) & (d.ag == ag)]
                f = s[s.net < 0]; u = s[s.net > 0]
                nf, bf, tf = slope(f.sd, f.ex, f.ts)
                nu, bu, tu = slope(u.su, u.ex, u.ts)
                res.append(dict(off=off, h=h, ag=ag, n_fall=nf, b_fall=bf, t_fall=tf, n_rise=nu, b_rise=bu, t_rise=tu))
    out["slopes by grid offset (fall: ex on downshare; rise: ex on upshare)"] = pd.DataFrame(res)

    s = d[(d.off == 0) & (d.h == 14) & (d.ag == "agitated") & (d.net < 0)].copy()
    s["q"] = pd.qcut(s.sd.rank(method="first"), 3, labels=["smooth", "mid", "jumpy"])
    out["agit fall h14 by downshare tercile"] = s.groupby("q").apply(lambda g: pd.Series(dict(zip(["n", "mean_ex", "t"], tmean(g.ex, g.ts)))))
    out["agit fall h14 by coin"] = s.groupby("coin").apply(lambda g: pd.Series(dict(zip(["n", "b", "t"], slope(g.sd, g.ex, g.ts))) | dict(mean_ex=g.ex.mean())))
    out["agit fall h14 by year"] = s.groupby("year").apply(lambda g: pd.Series(dict(zip(["n", "b", "t"], slope(g.sd, g.ex, g.ts))) | dict(mean_ex=g.ex.mean())))
    out["agit fall h14 by trend"] = s.groupby("tr").apply(lambda g: pd.Series(dict(zip(["n", "b", "t"], slope(g.sd, g.ex, g.ts))) | dict(mean_ex=g.ex.mean())))
    s2 = d[(d.off == 0) & (d.h == 28) & (d.ag == "agitated") & (d.net < 0)].copy()
    s2["q"] = pd.qcut(s2.sd.rank(method="first"), 3, labels=["smooth", "mid", "jumpy"])
    out["agit fall h28 by downshare tercile"] = s2.groupby("q").apply(lambda g: pd.Series(dict(zip(["n", "mean_ex", "t"], tmean(g.ex, g.ts)))))
    s3 = d[(d.off == 0) & (d.h == 28) & (d.ag == "calm") & (d.net > 0)].copy()
    s3["q"] = pd.qcut(s3.su.rank(method="first"), 3, labels=["smooth", "mid", "jumpy"])
    out["calm rise h28 by upshare tercile"] = s3.groupby("q").apply(lambda g: pd.Series(dict(zip(["n", "mean_ex", "t"], tmean(g.ex, g.ts)))))
    out["calm rise h28 by coin"] = s3.groupby("coin").apply(lambda g: pd.Series(dict(zip(["n", "b", "t"], slope(g.su, g.ex, g.ts))) | dict(mean_ex=g.ex.mean())))
    return out

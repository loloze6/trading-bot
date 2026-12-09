def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    H = [7, 14, 28]
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lr = np.log(c).diff()
            r28 = c / c.shift(28) - 1
            net = lr.rolling(28).sum()
            absum = lr.abs().rolling(28).sum()
            er = net / absum
            top3 = lr.rolling(28).apply(lambda x: np.sort(x)[-3:].clip(min=0).sum(), raw=True)
            bot3 = lr.rolling(28).apply(lambda x: (-np.sort(x)[:3]).clip(min=0).sum(), raw=True)
            share_up = np.where(net > 0, np.minimum(top3 / net, 1.0), np.nan)
            share_dn = np.where(net < 0, np.minimum(bot3 / (-net), 1.0), np.nan)
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    if np.isnan(net.iloc[i]):
                        continue
                    fwd = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, win=w, h=h, ts=df["timestamp"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     ag=df["regime_agitation"].iloc[i], tr=df["regime_trend"].iloc[i],
                                     r28=r28.iloc[i], er=er.iloc[i], su=share_up[i], sd=share_dn[i],
                                     fc=df["forecast"].iloc[i],
                                     ex=fwd - drift[(coin, h)], tot=fwd))
    d = pd.DataFrame(rows)
    d["dirn"] = np.sign(d["r28"])
    d["sx"] = d["dirn"] * d["ex"]  # continuation excess

    def tmean(s, ts):
        g = pd.DataFrame({"v": s.values, "ts": ts.values}).dropna().groupby("ts")["v"].sum()
        n = len(s.dropna())
        if n < 3:
            return (n, np.nan, np.nan)
        m = s.mean()
        se = np.sqrt(((g - g.index.map(lambda _: 0)) ** 0).sum())  # placeholder
        dev = pd.DataFrame({"v": s.values - m, "ts": ts.values}).dropna().groupby("ts")["v"].sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return (n, m, m / se)

    def slope(x, y, ts):
        k = pd.DataFrame({"x": x.values, "y": y.values, "ts": ts.values}).dropna()
        if len(k) < 20:
            return (len(k), np.nan, np.nan)
        xm = k.x - k.x.mean()
        b = (xm * (k.y - k.y.mean())).sum() / (xm ** 2).sum()
        e = k.y - k.y.mean() - b * xm
        sc = (xm * e).groupby(k.ts).sum()
        se = np.sqrt((sc ** 2).sum()) / (xm ** 2).sum()
        return (len(k), b, b / se)

    out = {}
    # 1. rising 28d, share of top-3 up days, by agitation, horizons
    res = []
    for h in H:
        for ag in ["calm", "agitated", "all"]:
            s = d[(d.h == h) & (d.r28 > 0)]
            if ag != "all":
                s = s[s.ag == ag]
            n, b, t = slope(s.su, s.ex, s.ts)
            n2, m, t2 = tmean(s.ex, s.ts)
            res.append(dict(h=h, ag=ag, n=n, slope_ex_on_share=b, t=t, mean_ex_rising=m, t_mean=t2))
    out["rise share slope (+slope = jumpy rises go up more)"] = pd.DataFrame(res)
    # 2. tercile of share, calm rising, h14
    s = d[(d.h == 14) & (d.r28 > 0) & (d.ag == "calm")].copy()
    s["q"] = pd.qcut(s.su.rank(method="first"), 3, labels=["smooth", "mid", "jumpy"])
    out["calm rising h14 by share tercile"] = s.groupby("q").apply(lambda g: pd.Series(dict(zip(["n", "mean_ex", "t"], tmean(g.ex, g.ts)))))
    # 3. continuation graded by efficiency ratio, both sides
    res = []
    for h in H:
        for ag in ["calm", "agitated", "all"]:
            for side in ["up", "down", "both"]:
                s = d[d.h == h]
                if ag != "all":
                    s = s[s.ag == ag]
                if side == "up": s = s[s.r28 > 0]
                if side == "down": s = s[s.r28 < 0]
                n, b, t = slope(s.er.abs(), s.sx, s.ts)
                n2, m, t2 = tmean(s.sx, s.ts)
                res.append(dict(h=h, ag=ag, side=side, n=n, slope_cont_on_ER=b, t=t, mean_cont=m, t_mean=t2))
    out["continuation vs smoothness ER"] = pd.DataFrame(res)
    # 4. continuation in direction graded by r28 size (plain momentum), calm/agit, h14
    res = []
    for ag in ["calm", "agitated"]:
        s = d[(d.h == 14) & (d.ag == ag)]
        n, b, t = slope(s.r28, s.ex, s.ts)
        res.append(dict(ag=ag, n=n, slope_ex_on_r28=b, t=t))
    out["momentum h14 slope of ex on r28"] = pd.DataFrame(res)
    # 5. calm rising h14 by trend and by coin
    s = d[(d.h == 14) & (d.r28 > 0) & (d.ag == "calm")]
    out["calm rising h14 by trend: slope ex on share"] = s.groupby("tr").apply(lambda g: pd.Series(dict(zip(["n", "b", "t"], slope(g.su, g.ex, g.ts)))))
    out["calm rising h14 by coin"] = s.groupby("coin").apply(lambda g: pd.Series(dict(zip(["n", "b", "t"], slope(g.su, g.ex, g.ts))) | dict(mean_ex=g.ex.mean())))
    out["calm rising h14 by year"] = s.groupby("year").apply(lambda g: pd.Series(dict(zip(["n", "b", "t"], slope(g.su, g.ex, g.ts))) | dict(mean_ex=g.ex.mean())))
    # 6. falling side mirror: share of bottom 3 down days
    res = []
    for h in H:
        for ag in ["calm", "agitated", "all"]:
            s = d[(d.h == h) & (d.r28 < 0)]
            if ag != "all": s = s[s.ag == ag]
            n, b, t = slope(s.sd, s.ex, s.ts)
            res.append(dict(h=h, ag=ag, n=n, slope_ex_on_downshare=b, t=t, mean_ex=s.ex.mean()))
    out["fall share slope (+slope = jumpy falls rebound)"] = pd.DataFrame(res)
    return out

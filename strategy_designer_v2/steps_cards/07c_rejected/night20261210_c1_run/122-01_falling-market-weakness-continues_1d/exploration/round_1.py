def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    # holding mean per coin per horizon (all windows, non-overlap grid)
    hold = {}
    for coin, ws in data["bars"].items():
        for H in (5, 10, 20):
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            hold[(coin, H)] = np.mean(rs) if rs else np.nan
        for w, b in ws.items():
            c = b["close"].values
            n = len(c)
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            r20 = np.full(n, np.nan)
            r20[20:] = c[20:] / c[:-20] - 1
            r5 = np.full(n, np.nan); r5[5:] = c[5:] / c[:-5] - 1
            for H in (5, 10, 20):
                for i in range(0, n - H, H):
                    if np.isnan(r20[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, H=H, i=i, trend=tr[i], ag=ag[i],
                                     r20=r20[i], r5=r5[i], fwd=c[i + H] / c[i] - 1,
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    df["hold"] = [hold[(a, h)] for a, h in zip(df.coin, df.H)]
    df["ex"] = df.fwd - df.hold
    out = {}
    # correlation of r20 with excess fwd by trend x horizon (positive slope = continuation)
    g = []
    for (t, H), d in df.groupby(["trend", "H"]):
        if len(d) < 20: continue
        s = stats.linregress(d.r20, d.ex)
        g.append(dict(trend=t, H=H, n=len(d), slope=s.slope, t=s.slope / s.stderr, mean_ex=d.ex.mean()))
    out["slope r20->excess by trend,H (pos=continuation)"] = pd.DataFrame(g)
    # falling, down only, quintiles of r20, H=10
    f = df[(df.trend == "falling") & (df.H == 10)].copy()
    f["q"] = pd.qcut(f.r20, 5, labels=False)
    out["falling H10 by r20 quintile"] = f.groupby("q").agg(n=("ex", "size"), r20=("r20", "mean"), ex=("ex", "mean"), fwd=("fwd", "mean"), up=("fwd", lambda x: (x > 0).mean()))
    # same for other trends
    o = df[(df.trend != "falling") & (df.trend != "unknown") & (df.H == 10)].copy()
    o["q"] = pd.qcut(o.r20, 5, labels=False)
    out["rising/choppy H10 by r20 quintile"] = o.groupby("q").agg(n=("ex", "size"), r20=("r20", "mean"), ex=("ex", "mean"), fwd=("fwd", "mean"))
    # falling by agitation slope H10 & H20
    g = []
    for (a, H), d in df[df.trend == "falling"].groupby(["ag", "H"]):
        if len(d) < 20: continue
        s = stats.linregress(d.r20, d.ex)
        g.append(dict(ag=a, H=H, n=len(d), slope=s.slope, t=s.slope / s.stderr))
    out["falling slope by agitation"] = pd.DataFrame(g)
    # by coin, falling H10
    g = []
    for cn, d in f.groupby("coin"):
        if len(d) < 10: continue
        s = stats.linregress(d.r20, d.ex)
        g.append(dict(coin=cn, n=len(d), slope=s.slope, t=s.slope / s.stderr, ex=d.ex.mean()))
    out["falling H10 by coin"] = pd.DataFrame(g)
    g = []
    for y, d in f.groupby("yr"):
        if len(d) < 10: continue
        s = stats.linregress(d.r20, d.ex)
        g.append(dict(yr=y, n=len(d), slope=s.slope, t=s.slope / s.stderr, ex=d.ex.mean()))
    out["falling H10 by year"] = pd.DataFrame(g)
    # short-term 5d drop in falling
    g = []
    for H, d in df[df.trend == "falling"].groupby("H"):
        d = d.dropna(subset=["r5"])
        s = stats.linregress(d.r5, d.ex)
        g.append(dict(H=H, n=len(d), slope=s.slope, t=s.slope / s.stderr))
    out["falling slope r5->excess"] = pd.DataFrame(g)
    return out

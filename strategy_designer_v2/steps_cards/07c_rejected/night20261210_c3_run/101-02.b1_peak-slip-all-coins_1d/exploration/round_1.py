def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            hi = c.rolling(20, min_periods=20).max()
            slip = (c / hi - 1) / sd
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year, h=h, i=i,
                                     rc=bool(rc.iloc[i]), slip=slip.iloc[i],
                                     ret=c.iloc[i + h] / c.iloc[i] - 1,
                                     ret520=(c.iloc[i + 20] / c.iloc[i + 5] - 1) if h == 20 else np.nan,
                                     ts=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows).dropna(subset=["slip"])
    # coin drift per h over all windows (all bars)
    m = df.groupby(["coin", "h"])["ret"].mean().rename("drift")
    df = df.join(m, on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]
    rcd = df[df.rc].copy()
    rcd["bin"] = pd.cut(rcd["slip"], [-99, -4, -2, -1, -1e-9, 1], labels=["<-4", "-4..-2", "-2..-1", "-1..0", "at high"])
    out = {}
    g = rcd.groupby(["h", "bin"], observed=True).agg(n=("ret", "size"), mean_ret=("ret", "mean"), mean_ex=("ex", "mean"),
                                                     share_up=("ret", lambda x: (x > 0).mean()))
    out["rising calm by slip bin and horizon"] = g
    res = []
    for h in (5, 10, 20):
        s = rcd[rcd.h == h]
        rr = stats.linregress(s["slip"], s["ex"])
        res.append(dict(h=h, n=len(s), slope=rr.slope, t=rr.slope / rr.stderr, corr=rr.rvalue))
    s = rcd[rcd.h == 20]
    rr = stats.linregress(s["slip"], s["ret520"])
    res.append(dict(h="5-20", n=len(s), slope=rr.slope, t=rr.slope / rr.stderr, corr=rr.rvalue))
    out["slope of excess return on slip (positive = deeper slip, lower return)"] = pd.DataFrame(res)
    # other regimes for comparison, h=10
    df["reg"] = np.where(df.rc, "rising calm", "other")
    o = df[(df.h == 10)].copy()
    o["deep"] = pd.cut(o["slip"], [-99, -3, -1, 1], labels=["deep<-3", "mid", "shallow/at high"])
    out["h10 by regime and depth"] = o.groupby(["reg", "deep"], observed=True).agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    s10 = rcd[rcd.h == 10].copy()
    s10["deep"] = s10["slip"] < -2
    out["rc h10 by coin, deep vs not"] = s10.groupby(["coin", "deep"]).agg(n=("ex", "size"), mean_ex=("ex", "mean")).unstack()
    out["rc h10 by year, deep vs not"] = s10.groupby(["year", "deep"]).agg(n=("ex", "size"), mean_ex=("ex", "mean")).unstack()
    out["rising calm grid cases h10 / h20"] = f"{(rcd.h==10).sum()} / {(rcd.h==20).sum()}"
    return out

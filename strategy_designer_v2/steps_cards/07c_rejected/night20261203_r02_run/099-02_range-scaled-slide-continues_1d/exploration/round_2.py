def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [5, 10]
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    def clt(s, y, x):
        s = s[[y, x, "day"]].dropna()
        if len(s) < 10: return (np.nan, np.nan, len(s))
        X = s[x] - s[x].mean(); b = (X * (s[y] - s[y].mean())).sum() / (X**2).sum()
        e = s[y] - s[y].mean() - b * X
        g = (X * e).groupby(s["day"]).sum()
        se = np.sqrt((g**2).sum()) / (X**2).sum()
        return (b, b / se, len(s))
    out = {}
    allrows = {}
    for h in H:
        for off in range(h):
            rows = []
            for coin, wins in bars.items():
                for w, df in wins.items():
                    df = df.reset_index(drop=True)
                    c = df["close"]; hi = df["high"]; lo = df["low"]
                    hh30 = c.rolling(30, min_periods=30).max()
                    hh60 = c.rolling(60, min_periods=60).max()
                    rng = (hi - lo).rolling(30, min_periods=30).mean()
                    dep = (hh30 - c) / rng
                    dep60 = (hh60 - c) / rng
                    since = c.rolling(30, min_periods=30).apply(lambda a: len(a) - 1 - np.argmax(a), raw=True)
                    sd = np.log(c).diff().rolling(30, min_periods=20).std()
                    zpct = np.log(c / hh30) / sd
                    r3 = c / c.shift(3) - 1
                    cc = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")
                    ts = pd.to_datetime(df["timestamp"])
                    n = len(df)
                    for i in range(off, n - h, h):
                        if not cc.iloc[i] or pd.isna(dep.iloc[i]): continue
                        rows.append(dict(coin=coin, w=w, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                         dep=dep.iloc[i], dep60=dep60.iloc[i], since=since.iloc[i],
                                         negz=-zpct.iloc[i], r3=r3.iloc[i],
                                         x=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]))
            allrows[(h, off)] = pd.DataFrame(rows)
    rob = []
    for (h, off), d in allrows.items():
        for x in ["dep", "dep60", "since", "negz"]:
            b, t, nn = clt(d, "x", x)
            rob.append(dict(h=h, off=off, x=x, slope=b, t=t, n=nn))
    rob = pd.DataFrame(rob)
    out["grid_offset_t"] = rob.pivot_table(index=["h", "off"], columns="x", values="t")
    out["grid_offset_n"] = rob.pivot_table(index=["h", "off"], columns="x", values="n")
    # pooled over offsets (overlapping, informative only): tercile means
    for h in H:
        d = pd.concat([allrows[(h, o)] for o in range(h)])
        d["terc"] = pd.qcut(d["dep"], 3, labels=["shallow", "mid", "deep"])
        d["bounce"] = np.where(d["r3"] > 0, "up3d", "down3d")
        out[f"h{h}_terc_bounce_mean"] = d.pivot_table(index="terc", columns="bounce", values="x", aggfunc="mean")
        out[f"h{h}_terc_bounce_n"] = d.pivot_table(index="terc", columns="bounce", values="x", aggfunc="count")
        out[f"h{h}_terc_by_coin"] = d.pivot_table(index="terc", columns="coin", values="x", aggfunc="mean")
        out[f"h{h}_terc_by_year"] = d.pivot_table(index="terc", columns="year", values="x", aggfunc="mean")
    return out

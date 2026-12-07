def explore(data):
    import numpy as np, pandas as pd
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; o = b["open"]; hi = b["high"]; lo = b["low"]
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std()
            rng = (hi - lo) / c / sd
            lsh = (np.minimum(o, c) - lo) / c / sd
            ush = (hi - np.maximum(o, c)) / c / sd
            cloc = (c - lo) / (hi - lo)
            ret5 = c / c.shift(5) - 1
            ts = pd.to_datetime(b["timestamp"])
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in H:
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=ts.iloc[i].normalize(), fa=bool(fa.iloc[i]),
                                     fwd=fwd.iloc[i], rng=rng.iloc[i], lsh=lsh.iloc[i], ush=ush.iloc[i],
                                     cloc=cloc.iloc[i], dret=r.iloc[i] / sd.iloc[i] if sd.iloc[i] else np.nan,
                                     ret5=ret5.iloc[i], year=ts.iloc[i].year, fc=b["forecast"].iloc[i]))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    fa = d[d.fa].copy()

    def clt(sub, x):
        s = sub.dropna(subset=[x, "ex"])
        if len(s) < 20:
            return (np.nan, np.nan, len(s))
        X = s[x] - s[x].mean(); y = s["ex"] - s["ex"].mean()
        beta = (X * y).sum() / (X ** 2).sum()
        e = y - beta * X
        sc = (X * e).groupby(s["day"]).sum()
        G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
        return (beta, beta / se, len(s))

    out = {}
    res = []
    for h in H:
        sub = fa[fa.h == h]
        for x in ["rng", "lsh", "ush", "cloc", "dret", "ret5"]:
            b_, t_, n_ = clt(sub, x)
            res.append(dict(h=h, x=x, slope=b_, t=t_, n=n_, days=sub.day.nunique()))
    out["slopes_fa"] = pd.DataFrame(res)
    # quintiles of lower shadow and of range at h=10 and h=5
    q = []
    for h in [3, 5, 10]:
        sub = fa[fa.h == h].dropna(subset=["lsh", "rng", "cloc"]).copy()
        for x in ["lsh", "rng", "cloc", "dret"]:
            sub["q"] = pd.qcut(sub[x].rank(method="first"), 5, labels=False)
            g = sub.groupby("q")["ex"].agg(["mean", "count"])
            q.append(pd.Series(g["mean"].values, index=[f"h{h}_{x}_q{i}" for i in g.index]))
    out["quintiles_ex"] = pd.concat(q).round(4)
    # baseline: falling agitated excess vs other
    out["fa_mean_ex"] = d.groupby(["h", "fa"])["ex"].agg(["mean", "count"]).round(4)
    # by coin and year at h=10 for lsh slope
    sub = fa[fa.h == 5]
    bc = []
    for coin, s in sub.groupby("coin"):
        b_, t_, n_ = clt(s, "lsh"); bc.append(dict(coin=coin, slope=b_, t=t_, n=n_, mean_ex=s.ex.mean()))
    out["h5_lsh_by_coin"] = pd.DataFrame(bc)
    by = []
    for y, s in sub.groupby("year"):
        b_, t_, n_ = clt(s, "lsh"); by.append(dict(year=y, slope=b_, t=t_, n=n_, mean_ex=s.ex.mean()))
    out["h5_lsh_by_year"] = pd.DataFrame(by)
    return out

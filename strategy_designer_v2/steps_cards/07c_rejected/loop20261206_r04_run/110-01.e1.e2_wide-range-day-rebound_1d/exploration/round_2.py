def explore(data):
    import numpy as np, pandas as pd
    rows = []
    H = [1, 2, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; o = b["open"]; hi = b["high"]; lo = b["low"]
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std()
            rngp = (hi - lo) / c
            lsh = (np.minimum(o, c) - lo) / c / sd
            lshr = (np.minimum(o, c) - lo) / (hi - lo)
            cloc = (c - lo) / (hi - lo)
            low20 = lo.shift(1).rolling(20, min_periods=15).min()
            pierce = (low20 - lo) / c / sd  # how far the low broke the prior 20-day low
            rec = (c - lo) / c / sd  # how far it closed off the low
            ma200 = c.rolling(200, min_periods=150).mean()
            dist = (c / ma200 - 1)
            ret20 = c / c.shift(20) - 1
            ts = pd.to_datetime(b["timestamp"])
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in H:
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=ts.iloc[i].normalize(), fa=bool(fa.iloc[i]),
                                     fwd=fwd.iloc[i], lsh=lsh.iloc[i], lshr=lshr.iloc[i], cloc=cloc.iloc[i],
                                     pierce=pierce.iloc[i], rec=rec.iloc[i], dist=dist.iloc[i],
                                     ret20=ret20.iloc[i], year=ts.iloc[i].year,
                                     lsh_x_cloc=lsh.iloc[i] * cloc.iloc[i] if not pd.isna(cloc.iloc[i]) else np.nan,
                                     wick_after_break=(rec.iloc[i] if pierce.iloc[i] > 0 else 0.0) if not pd.isna(pierce.iloc[i]) else np.nan))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    fa = d[d.fa].copy()

    def clt(sub, x):
        s = sub.dropna(subset=[x, "ex"])
        if len(s) < 20:
            return (np.nan, np.nan, len(s))
        X = s[x] - s[x].mean(); y = s["ex"] - s["ex"].mean()
        if (X ** 2).sum() == 0:
            return (np.nan, np.nan, len(s))
        beta = (X * y).sum() / (X ** 2).sum()
        e = y - beta * X
        sc = (X * e).groupby(s["day"]).sum()
        G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
        return (beta, beta / se, len(s))

    def mt(sub, col):
        s = sub.dropna(subset=[col])
        g = s.groupby("day")[col].sum()
        G = len(g); m = s[col].mean()
        se = np.sqrt((((s[col] - m)).groupby(s["day"]).sum() ** 2).sum() * G / (G - 1)) / len(s)
        return m, m / se, len(s), G

    out = {}
    res = []
    for h in H:
        sub = fa[fa.h == h]
        for x in ["lsh", "lshr", "lsh_x_cloc", "pierce", "rec", "wick_after_break", "dist", "ret20"]:
            b_, t_, n_ = clt(sub, x)
            res.append(dict(h=h, x=x, slope=b_, t=t_, n=n_))
    out["slopes_fa"] = pd.DataFrame(res)
    base = []
    for h in H:
        for flag in [True, False]:
            m, t, n, G = mt(d[(d.h == h) & (d.fa == flag)], "ex")
            m2, t2, _, _ = mt(d[(d.h == h) & (d.fa == flag)], "fwd")
            base.append(dict(h=h, fa=flag, mean_ex=m, t_ex=t, mean_total=m2, t_total=t2, n=n, days=G))
    out["base_fa"] = pd.DataFrame(base)
    by = []
    for h in [3, 10]:
        for (k, s) in fa[fa.h == h].groupby("coin"):
            by.append(dict(h=h, grp=k, mean_ex=s.ex.mean(), mean_total=s.fwd.mean(), n=len(s)))
        for (k, s) in fa[fa.h == h].groupby("year"):
            by.append(dict(h=h, grp=str(k), mean_ex=s.ex.mean(), mean_total=s.fwd.mean(), n=len(s)))
    out["fa_by_coin_year"] = pd.DataFrame(by).round(4)
    # depth quintiles (dist to 200d mean) and ret20 at h=3,5
    q = []
    for h in [3, 5]:
        sub = fa[fa.h == h].dropna(subset=["dist", "ret20"]).copy()
        for x in ["dist", "ret20"]:
            sub["q"] = pd.qcut(sub[x].rank(method="first"), 4, labels=False)
            g = sub.groupby("q")["ex"].mean()
            q.append(pd.Series(g.values, index=[f"h{h}_{x}_q{i}" for i in g.index]))
    out["quartiles_ex"] = pd.concat(q).round(4)
    return out

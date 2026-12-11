def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); lo = b["low"].astype(float); hi = b["high"].astype(float)
            lo30 = c.shift(1).rolling(30, min_periods=30).min()
            depth = c / lo30 - 1
            lowlo30 = lo.shift(1).rolling(30, min_periods=30).min()
            ldepth = lo / lowlo30 - 1
            newlow = (depth < 0).astype(float)
            nlows10 = newlow.rolling(10, min_periods=10).sum()
            r30p = c / c.shift(30) - 1
            r10p = c / c.shift(10) - 1
            clv = (c - lo) / (hi - lo).replace(0, np.nan)
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            fc = b["forecast"].astype(float)
            n = len(b)
            for h in [3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                for i in range(n):
                    if not fa.iloc[i] or pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, grid=(i % h == 0), depth=depth.iloc[i],
                                     ldepth=ldepth.iloc[i], nlows10=nlows10.iloc[i], r30p=r30p.iloc[i],
                                     r10p=r10p.iloc[i], clv=clv.iloc[i], fc=fc.iloc[i], fwd=fwd.iloc[i]))
    df = pd.DataFrame(rows)
    out = {}
    cnt = df[df.h == 3].groupby(["coin", "w"]).size()
    out["fa_bars_per_coin"] = df[df.h == 3].groupby("coin").agg(n=("fwd", "size"), nwin=("w", "nunique"),
                                                               depth_na=("depth", lambda x: x.isna().mean()),
                                                               fc_pos=("fc", lambda x: (x > 0).sum()))
    res = []
    for h in [3, 5, 10]:
        g = df[df.h == h]
        for name, mask in [("fc>0 all bars", g.fc > 0), ("depth<0 all bars", g.depth < 0),
                           ("lowdepth<0 all bars", g.ldepth < 0),
                           ("depth 0-5% all", (g.depth >= 0) & (g.depth < 0.05)),
                           ("depth>=5% all", g.depth >= 0.05)]:
            s = g[mask].fwd
            res.append(dict(h=h, grp=name, n=len(s), mean=s.mean(), median=s.median(), hit=(s > 0).mean()))
        res.append(dict(h=h, grp="all FA", n=len(g), mean=g.fwd.mean(), median=g.fwd.median(), hit=(g.fwd > 0).mean()))
    out["groups_overlapping"] = pd.DataFrame(res)
    # graded regressions on grid FA bars
    reg = []
    for h in [3, 5, 10]:
        g = df[(df.h == h) & df.grid]
        for x in ["depth", "ldepth", "r30p", "r10p", "nlows10", "clv"]:
            gg = g[[x, "fwd"]].dropna()
            if len(gg) > 10:
                sl = stats.linregress(gg[x], gg.fwd)
                reg.append(dict(h=h, x=x, n=len(gg), slope=sl.slope, t=sl.slope / sl.stderr, r=sl.rvalue))
    out["grid_slopes"] = pd.DataFrame(reg)
    g = df[(df.h == 5) & df.grid].copy()
    g["r30b"] = pd.qcut(g.r30p, 4)
    out["h5_grid_by_r30"] = g.groupby("r30b").fwd.agg(["count", "mean", "median"])
    g["r10b"] = pd.qcut(g.r10p, 4)
    out["h5_grid_by_r10"] = g.groupby("r10b").fwd.agg(["count", "mean", "median"])
    g3 = df[(df.h == 3) & df.grid].copy()
    g3["r10b"] = pd.qcut(g3.r10p, 4)
    out["h3_grid_by_r10"] = g3.groupby("r10b").fwd.agg(["count", "mean", "median"])
    g3["ldb"] = pd.cut(g3.ldepth, [-1, 0, 0.05, 0.15, 10])
    out["h3_grid_by_lowdepth"] = g3.groupby("ldb").fwd.agg(["count", "mean", "median"])
    # trades of the book
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t):
                tr.append(t.assign(coin=coin))
    if tr:
        T = pd.concat(tr)
        out["trades"] = T.groupby("coin").agg(n=("net_profit_loss_percent", "size"),
                                             mean_net=("net_profit_loss_percent", "mean"),
                                             mean_gross=("profit_loss_percent", "mean"),
                                             hit=("net_profit_loss_percent", lambda x: (x > 0).mean()),
                                             days=("duration_minutes", lambda x: x.mean() / 1440))
    return out

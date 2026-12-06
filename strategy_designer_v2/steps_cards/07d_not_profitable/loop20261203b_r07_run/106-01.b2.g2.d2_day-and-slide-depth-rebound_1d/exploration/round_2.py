def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            usual = r1.abs().rolling(20, min_periods=10).mean()
            dayz = -r1 / usual
            r10 = c.shift(1) / c.shift(11) - 1
            slidez = -r10 / (usual * np.sqrt(10))
            inreg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "r1": r1, "dayz": dayz,
                               "slidez": slidez, "fc": b["forecast"].astype(float),
                               "alloc": b["postRebalance_current_allocation"].astype(float),
                               "nxt": r1.shift(-1), "inreg": inreg,
                               "ma200": c / c.rolling(200, min_periods=50).mean() - 1})
            for h in (3, 5, 10, 20):
                df["r%d" % h] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    for h in (3, 5, 10, 20):
        g = A[A.pos % h == 0]
        A["x%d" % h] = A["r%d" % h] - A.coin.map(g.groupby("coin")["r%d" % h].mean())
    R = A[A.inreg].copy()
    R["down"] = R.r1 < 0
    # pooled over grid offsets (each offset is a non-overlapping grid); report mean over offsets and n per offset
    def gridstat(mask_fn, h):
        res = []
        for off in range(h):
            G = R[(R.pos % h) == off]
            m = mask_fn(G)
            v = G.loc[m, "x%d" % h].dropna()
            if len(v) > 1:
                res.append((len(v), v.mean(), v.mean() / (v.std() / np.sqrt(len(v)))))
        if not res:
            return [np.nan] * 3
        r = np.array(res)
        return [r[:, 0].mean(), r[:, 1].mean(), r[:, 2].mean()]
    dz_cut = R.loc[R.down, "dayz"].quantile([1/3, 2/3]).values
    fcpos = R.loc[R.fc > 0, "fc"].median()
    tab = {}
    for h in (3, 5, 10, 20):
        tab[("all regime", h)] = gridstat(lambda G: G.index == G.index, h)
        tab[("up day", h)] = gridstat(lambda G: G.r1 >= 0, h)
        tab[("down small fall", h)] = gridstat(lambda G: G.down & (G.dayz <= dz_cut[0]), h)
        tab[("down mid fall", h)] = gridstat(lambda G: G.down & (G.dayz > dz_cut[0]) & (G.dayz <= dz_cut[1]), h)
        tab[("down big fall", h)] = gridstat(lambda G: G.down & (G.dayz > dz_cut[1]), h)
        tab[("fc>median", h)] = gridstat(lambda G: G.fc > fcpos, h)
        tab[("fc 0", h)] = gridstat(lambda G: G.fc <= 0, h)
        tab[("big fall & below200", h)] = gridstat(lambda G: G.down & (G.dayz > dz_cut[1]) & (G.ma200 < 0), h)
        tab[("big fall & above200", h)] = gridstat(lambda G: G.down & (G.dayz > dz_cut[1]) & (G.ma200 >= 0), h)
        tab[("no big fall & below200", h)] = gridstat(lambda G: ~(G.down & (G.dayz > dz_cut[1])) & (G.ma200 < 0), h)
    T = pd.DataFrame(tab, index=["n per grid", "mean x", "t"]).T
    out["excess by case and horizon (avg over grid offsets)"] = T
    # book behaviour: why allocated when fc==0
    out["share regime bars alloc>0.01 & fc<=0"] = float(((R.alloc > 0.01) & (R.fc <= 0)).mean())
    R["grp"] = np.where(R.fc > 0, "fc>0", "fc0")
    R["al"] = R.alloc > 0.01
    s = R.groupby(["grp", "al"]).nxt.agg(["count", "mean", "std"])
    s["t"] = s["mean"] / (s["std"] / np.sqrt(s["count"]))
    out["next-day ret by fc and allocated"] = s
    out["mean alloc when fc>0 / fc0"] = R.groupby("grp").alloc.mean()
    # bars since last positive forecast vs next-day return
    rows2 = []
    for (coin, w), g in A.groupby(["coin", "w"]):
        last = -999; since = []
        for i, f in enumerate(g.fc.values):
            if f > 0: last = i
            since.append(i - last)
        g = g.assign(since=since)
        rows2.append(g[g.inreg])
    S = pd.concat(rows2)
    S["grp"] = pd.cut(S.since, [-1, 0, 2, 5, 10, 30, 2000])
    s = S.groupby("grp").nxt.agg(["count", "mean", "std"])
    s["t"] = s["mean"] / (s["std"] / np.sqrt(s["count"]))
    out["next-day ret by days since last fc>0"] = s
    # book daily vs holding on regime days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            reg = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values
            d = d.reset_index(drop=True).copy()
            if len(d) == len(b):
                d["reg"] = pd.Series(reg).shift(1).values
                dd.append(d.assign(coin=coin))
    if dd:
        D = pd.concat(dd)
        D = D[D.reg == True]
        out["book vs coin on regime days: mean, std"] = pd.DataFrame({"book": [D.book_return.mean(), D.book_return.std()],
                                                                       "coin": [D.coin_return.mean(), D.coin_return.std()]}, index=["mean", "std"])
        out["corr book coin"] = float(D[["book_return", "coin_return"]].corr().iloc[0, 1])
    return out

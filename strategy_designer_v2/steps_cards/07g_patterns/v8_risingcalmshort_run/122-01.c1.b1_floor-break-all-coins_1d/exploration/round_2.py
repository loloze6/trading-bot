def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [5, 10, 20]
    rows = []
    drifts = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drifts[(coin, h)] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; lo = b["low"]; hi = b["high"]
            r1 = c.pct_change()
            hi20 = hi.rolling(20).max(); hi40 = hi.rolling(40).max()
            # days since 20-day high
            age = pd.Series(np.nan, index=b.index)
            for i in range(19, len(b)):
                wnd = hi.iloc[i-19:i+1].values
                age.iloc[i] = 19 - int(np.argmax(wnd))
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "d20": c / hi20 - 1, "d40": c / hi40 - 1,
                "d20s": (c / hi20 - 1) / r1.rolling(20).std(),
                "age20": age,
                "brk": c < lo.shift(1).rolling(20).min(),
                "vr": r1.rolling(10).std() / r1.rolling(40).std(),
            })
            for h in H:
                fr = c.shift(-h) / c - 1
                f[f"x{h}"] = -(fr - drifts[(coin, h)])
                f[f"g{h}"] = (f["pos"] % h == 0) & fr.notna()
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    rc = df[df.rc]

    def tday(s, days):
        d = pd.Series(s.values).groupby(days.values).sum()
        return s.mean() / (np.sqrt(((d - d.mean()*0) ** 2).sum()) / len(s)), len(d)

    feats = ["d20", "d40", "d20s", "age20", "vr"]
    res = []; qs = []
    for h in H:
        g = rc[rc[f"g{h}"]]
        for ft in feats:
            s = g[[ft, f"x{h}", "day", "win", "coin"]].dropna()
            if len(s) < 15: continue
            r, p = stats.spearmanr(s[ft], s[f"x{h}"])
            med = s[ft].median()
            lowh = s[s[ft] <= med]; highh = s[s[ft] > med]
            tl, nl = tday(lowh[f"x{h}"], lowh["day"])
            res.append({"h": h, "feat": ft, "n": len(s), "spear": r, "p": p,
                        "x_low_half": lowh[f"x{h}"].mean(), "t_low": tl, "days_low": nl,
                        "x_high_half": highh[f"x{h}"].mean(),
                        "welch_t": stats.ttest_ind(lowh[f"x{h}"], highh[f"x{h}"], equal_var=False).statistic})
            if h == 10:
                s = s.assign(qq=pd.qcut(s[ft].rank(method="first"), 5, labels=False))
                for k, gg in s.groupby("qq"):
                    qs.append({"feat": ft, "q": k, "n": len(gg), "fm": gg[ft].mean(), "x10": gg["x10"].mean()})
    out["rc features vs short excess"] = pd.DataFrame(res)
    out["rc quintiles h10"] = pd.DataFrame(qs)

    # d20 stability: spearman by window group and coin, h=5
    g = rc[rc["g5"]][["d20", "x5", "win", "coin"]].dropna()
    g["wn"] = g["win"].str[1:].astype(int)
    g["half"] = np.where(g["wn"] <= 9, "w1-9", "w10-18")
    st = []
    for k, gg in g.groupby("half"):
        r, p = stats.spearmanr(gg["d20"], gg["x5"]); st.append({"grp": k, "n": len(gg), "spear": r, "p": p})
    for k, gg in g.groupby("coin"):
        if len(gg) >= 12:
            r, p = stats.spearmanr(gg["d20"], gg["x5"]); st.append({"grp": k, "n": len(gg), "spear": r, "p": p})
    out["d20 vs x5 stability"] = pd.DataFrame(st)

    # break bars: d20 among breaks (all bars, not grid) h10
    bb = rc[rc.brk][["d20", "age20", "x10", "x20", "day"]].dropna()
    out["break bars count"] = len(bb)
    if len(bb) > 8:
        out["break bars spearman d20/x20"] = float(stats.spearmanr(bb["d20"], bb["x20"])[0])
    return out

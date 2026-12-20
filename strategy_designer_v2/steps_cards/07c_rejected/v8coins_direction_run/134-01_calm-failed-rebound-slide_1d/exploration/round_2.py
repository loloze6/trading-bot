def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [10, 20]
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            g = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                g += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(g) if g else np.nan
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]; r = c.pct_change(); sd = r.rolling(20).std(); z1 = r / sd
            z2 = (c / c.shift(2) - 1) / sd
            n = len(df)
            fc = df["forecast"]
            for t in range(3, n):
                f = t - 2
                if df["regime_agitation"].iloc[t] != "calm":
                    continue
                sharp = bool(z1.iloc[f] <= -2)
                slide2 = z2.iloc[t]
                rec = dict(coin=coin, w=w, t=t, sharp=sharp, z2=slide2, fc=fc.iloc[t],
                           day=pd.to_datetime(df["timestamp"].iloc[t]).floor("D"))
                for h in H:
                    rec[f"ex{h}"] = c.iloc[t + h] / c.iloc[t] - 1 - drift[(coin, h)] if t + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    # grid sample for controls: every 10th calm bar? use greedy non-overlap per group
    def greedy(g):
        keep = []; last = -999
        for i, r in g.sort_values("t").iterrows():
            if r.t - last >= 10:
                keep.append(i); last = r.t
        return keep
    def tday(g, col):
        g = g.dropna(subset=[col]); x = g[col]
        if len(x) < 3: return pd.Series(dict(n=len(x)))
        m = x.mean(); dev = (x - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(x)
        return pd.Series(dict(n=len(x), days=g.day.nunique(), mean=m, t_day=m / se))
    def slope(g, xcol, ycol):
        g = g.dropna(subset=[xcol, ycol])
        if len(g) < 5: return pd.Series(dict(n=len(g)))
        x = g[xcol] - g[xcol].mean(); y = g[ycol]
        b = (x * (y - y.mean())).sum() / (x ** 2).sum()
        res = y - y.mean() - b * x
        s = (x * res).groupby(g["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (x ** 2).sum()
        return pd.Series(dict(n=len(g), slope=b, t_day=b / se))
    sh = d[d.sharp]
    sh = sh.loc[[i for _, g in sh.groupby(["coin", "w"]) for i in greedy(g)]]
    sh["slidebin"] = np.where(sh.z2 < 0, "slide", "rebound")
    for h in H:
        out[f"sharp: slope ex{h} on z2 (all)"] = slope(sh, "z2", f"ex{h}")
        out[f"sharp: slope ex{h} on z2 (slides only)"] = slope(sh[sh.z2 < 0], "z2", f"ex{h}")
        out[f"sharp: slope ex{h} on recorded forecast"] = slope(sh, "fc", f"ex{h}")
        a = sh[sh.slidebin == "slide"][f"ex{h}"].dropna(); b = sh[sh.slidebin == "rebound"][f"ex{h}"].dropna()
        out[f"sharp: slide minus rebound ex{h} Welch"] = pd.Series(dict(diff=a.mean() - b.mean(), t=stats.ttest_ind(a, b, equal_var=False).statistic, na=len(a), nb=len(b)))
    out["sharp: corr z2 vs recorded forecast"] = float(sh[["z2", "fc"]].corr().iloc[0, 1])
    out["sharp slides: share forecast 0"] = float((sh[sh.z2 < 0].fc == 0).mean())
    # control: two-day slide with no sharp fall
    ns = d[(~d.sharp) & (d.z2 < 0)]
    ns = ns.loc[[i for _, g in ns.groupby(["coin", "w"]) for i in greedy(g)]]
    ns["zq"] = pd.qcut(ns.z2, 3, labels=False, duplicates="drop")
    out["no sharp fall, 2d slide by tercile ex10"] = ns.groupby("zq").apply(lambda g: pd.concat([tday(g, "ex10"), pd.Series(dict(z2=g.z2.mean()))]))
    out["no sharp fall, 2d slide ex20"] = tday(ns, "ex20")
    allc = d.loc[[i for _, g in d.groupby(["coin", "w"]) for i in greedy(g)]]
    out["all calm bars ex10 ex20"] = pd.concat([tday(allc, "ex10"), tday(allc, "ex20")], axis=1)
    return out

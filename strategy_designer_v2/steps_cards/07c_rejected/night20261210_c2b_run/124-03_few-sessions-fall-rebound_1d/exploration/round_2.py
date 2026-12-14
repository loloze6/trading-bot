def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = (1, 2, 3, 5, 10)
    drift = {}
    rows = []
    for coin, wins in data["bars"].items():
        allret = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; n = len(c)
            for h in H:
                for i in range(0, n - h, h):
                    allret[h].append(c[i + h] / c[i] - 1)
            r = pd.Series(c).pct_change().values
            for i in range(10, n):
                if not (b.loc[i, "regime_trend"] == "falling" and b.loc[i, "regime_agitation"] == "agitated"):
                    continue
                vol = np.nanstd(r[max(1, i - 60):i + 1])
                net = c[i] / c[i - 10] - 1
                dr = r[i - 9:i + 1]
                drops = np.sort(dr[dr < 0])
                share = np.nan
                if net < 0 and len(drops):
                    share = min(-np.log1p(drops[:2]).sum() / -np.log(c[i] / c[i - 10]), 5)
                # age of the largest drop in the 10 days (0 = today)
                age = 9 - int(np.nanargmin(dr)) if np.isfinite(dr).all() else np.nan
                row = dict(coin=coin, w=w, i=i, net10=net, share=share, vol=vol,
                           z1=r[i] / vol if vol > 0 else np.nan,
                           z3=(c[i] / c[i - 3] - 1) / (vol * np.sqrt(3)) if vol > 0 else np.nan,
                           z10=net / (vol * np.sqrt(10)) if vol > 0 else np.nan,
                           maxz=(drops[0] / vol) if (len(drops) and vol > 0) else 0, age=age)
                for h in H:
                    row[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(row)
        drift[coin] = {h: np.mean(v) for h, v in allret.items()}
    df = pd.DataFrame(rows)
    for h in H:
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(lambda k: drift[k][h])
    out = {"regime bars": len(df), "regime bars in fall": int((df.net10 < 0).sum())}
    # slope t of x_h on variable, on non-overlapping grids (offset 0..h-1 averaged), plus all-bars spearman
    def gridt(sub, v, h):
        ts = []; ns = []
        for off in range(h):
            g = sub[(sub.i - off) % h == 0][[v, f"x{h}"]].dropna()
            if len(g) > 8:
                sl = stats.linregress(g[v], g[f"x{h}"])
                ts.append(sl.slope / sl.stderr); ns.append(len(g))
        return (np.mean(ts) if ts else np.nan, np.mean(ns) if ns else np.nan)
    res = {}
    fall = df[df.net10 < 0]
    for v, sub in [("share", fall), ("maxz", fall), ("age", fall), ("z1", df), ("z3", df), ("z10", df)]:
        for h in H:
            t, nn = gridt(sub, v, h)
            res[(v, f"t{h}")] = t
            res[(v, f"n{h}")] = nn
    out["grid slope t (avg over offsets) and n"] = pd.Series(res).unstack()
    def summ(g):
        d = {}
        for h in H:
            x = g[f"x{h}"].dropna(); d[f"m{h}"] = x.mean(); d[f"n{h}"] = len(x)
        return pd.Series(d)
    df["z3q"] = pd.qcut(df.z3, 4, labels=["q1 fell most", "q2", "q3", "q4 rose most"])
    out["by z3 quartile (all regime bars, overlapping)"] = df.groupby("z3q").apply(summ)
    df["z1q"] = pd.qcut(df.z1, 4, labels=["q1 fell most", "q2", "q3", "q4"])
    out["by z1 quartile (overlapping)"] = df.groupby("z1q").apply(summ)
    fall2 = fall.copy()
    fall2["agebin"] = pd.cut(fall2.age, [-1, 1, 4, 9], labels=["0-1d", "2-4d", "5-9d"])
    out["falls by age of largest drop"] = fall2.groupby("agebin").apply(summ)
    fall2["sq"] = pd.qcut(fall2.share, 3, labels=["low", "mid", "high"])
    out["falls by share tercile (overlapping)"] = fall2.groupby("sq").apply(summ)
    out["falls share x age mean x3"] = fall2.pivot_table(index="sq", columns="agebin", values="x3", aggfunc="mean")
    out["falls share x age n"] = fall2.pivot_table(index="sq", columns="agebin", values="x3", aggfunc="count")
    q1 = df[df.z3q == "q1 fell most"]
    out["z3 q1 x3 by coin"] = q1.groupby("coin")["x3"].agg(["mean", "count"])
    out["z3 q1 x3 by window"] = q1.groupby("w")["x3"].agg(["mean", "count"])
    return out

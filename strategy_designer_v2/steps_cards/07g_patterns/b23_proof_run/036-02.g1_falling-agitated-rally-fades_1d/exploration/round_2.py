def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rr = ((h - l) / c).rolling(30, min_periods=20).mean()
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            ma = c.rolling(60, min_periods=40).mean()
            ret20 = c.pct_change(20)
            clpos = (c - l) / (h - l)
            fwd1 = c.shift(-1) / c - 1
            fwd2 = c.shift(-2) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            fa = b["regime"].isin(["mean_reversion", "unknown"]).astype(int)
            for i in range(len(b)):
                rows.append(dict(coin=coin, win=w, pos=i, s1=r1.iloc[i] / rr.iloc[i] if rr.iloc[i] else np.nan,
                                 vol=sd30.iloc[i], above=float(c.iloc[i] > ma.iloc[i]) if not pd.isna(ma.iloc[i]) else np.nan,
                                 ret20=ret20.iloc[i], clpos=clpos.iloc[i], fa=fa.iloc[i],
                                 wd=ts.iloc[i].dayofweek, yr=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                 f1=fwd1.iloc[i], f2=fwd2.iloc[i]))
    df = pd.DataFrame(rows)
    df["d1"] = df.groupby("coin")["f1"].transform("mean")
    df["a1"] = df["f1"] - df["d1"]
    df["vq"] = df.groupby("coin")["vol"].transform(lambda x: pd.qcut(x, 2, labels=False, duplicates="drop"))
    g1 = df[df.pos % 1 == 0].dropna(subset=["s1", "a1"]).copy()
    g1["q"] = pd.qcut(g1["s1"], 5, labels=False)

    def ct(sub, col="a1"):
        s = sub.groupby("day")[col].sum() if len(sub) else pd.Series(dtype=float)
        nd = len(s)
        if nd < 5:
            return (np.nan, np.nan, nd)
        m = sub[col].mean()
        se = np.sqrt(((s - sub.groupby("day")[col].count() * m) ** 2).sum()) / len(sub)
        return (m, m / se, nd)
    lo = g1[g1.q == 0]
    out["low quintile s1 clustered"] = pd.Series(ct(lo), index=["mean", "t_day", "days"])
    out["low q by year"] = pd.DataFrame({y: ct(s) for y, s in lo.groupby("yr")}, index=["mean", "t", "days"]).T
    out["low q by coin"] = pd.DataFrame({y: ct(s) for y, s in lo.groupby("coin")}, index=["mean", "t", "days"]).T
    out["low q by vol half"] = pd.DataFrame({y: ct(s) for y, s in lo.groupby("vq")}, index=["mean", "t", "days"]).T
    out["low q by above60ma"] = pd.DataFrame({y: ct(s) for y, s in lo.groupby("above")}, index=["mean", "t", "days"]).T
    out["low q by fa"] = pd.DataFrame({y: ct(s) for y, s in lo.groupby("fa")}, index=["mean", "t", "days"]).T
    lo2 = lo.dropna(subset=["clpos"]).copy()
    lo2["cq"] = pd.qcut(lo2["clpos"], 3, labels=False, duplicates="drop")
    out["low q by close position tercile"] = pd.DataFrame({y: ct(s) for y, s in lo2.groupby("cq")}, index=["mean", "t", "days"]).T
    # graded within down days: s1<0
    dn = g1[g1.s1 < 0]
    rho, p = stats.spearmanr(dn["s1"], dn["a1"])
    out["spearman s1 vs a1 on down days"] = pd.Series([rho, p, len(dn)], index=["rho", "p", "n"])
    up = g1[g1.s1 > 0]
    rho, p = stats.spearmanr(up["s1"], up["a1"])
    out["spearman s1 vs a1 on up days"] = pd.Series([rho, p, len(up)], index=["rho", "p", "n"])
    # 2-day horizon, non-overlapping grid
    g2 = df[df.pos % 2 == 0].dropna(subset=["s1", "f2"]).copy()
    g2["a2"] = g2["f2"] - g2.groupby("coin")["f2"].transform("mean")
    g2["q"] = pd.qcut(g2["s1"], 5, labels=False)
    out["H2 by s1 quintile clustered"] = pd.DataFrame({y: ct(s, "a2") for y, s in g2.groupby("q")}, index=["mean", "t", "days"]).T
    # friday by year
    fr = g1[g1.wd == 4]
    out["friday by year"] = pd.DataFrame({y: ct(s) for y, s in fr.groupby("yr")}, index=["mean", "t", "days"]).T
    out["friday clustered"] = pd.Series(ct(fr), index=["mean", "t", "days"])
    # 20-day return quintile -> next day
    g1b = g1.dropna(subset=["ret20"]).copy()
    g1b["rq"] = g1b.groupby("coin")["ret20"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["low q s1 by ret20 quintile"] = pd.DataFrame({y: ct(s) for y, s in g1b[g1b.q == 0].groupby("rq")}, index=["mean", "t", "days"]).T
    return out

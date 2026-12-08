def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            r = c.pct_change()
            n = len(c)
            ret28 = c / c.shift(28) - 1
            up = (r > 0).astype(float).where(r.notna())
            upsh = up.rolling(28).mean()
            absum = np.log(c).diff().abs().rolling(28).sum()
            eff = np.log(c / c.shift(28)) / absum  # signed efficiency
            maxday = r.abs().rolling(28).max()
            jump = maxday / absum  # share of path from largest day
            for h in (7, 14, 28):
                fwd = c.shift(-h) / c - 1
                grid = np.arange(0, n, h)
                for i in grid:
                    if pd.isna(fwd.iloc[i]) or pd.isna(ret28.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, ret28=ret28.iloc[i], upsh=upsh.iloc[i],
                                     eff=eff.iloc[i], jump=jump.iloc[i], fwd=fwd.iloc[i],
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    # holding: coin mean fwd over all windows per h (grid incl all bars with fwd)
    hold = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - hold
    def reg(sub, x):
        s = sub[[x, "ex"]].dropna()
        if len(s) < 20: return (np.nan, np.nan, len(s))
        lr = stats.linregress(s[x], s["ex"])
        return (lr.slope, lr.slope / lr.stderr, len(s))
    out = {}
    tab = []
    for h in (7, 14, 28):
        dh = d[d.h == h]
        pos = dh[dh.ret28 > 0]; neg = dh[dh.ret28 < 0]
        for name, sub, x in [("pos:upsh", pos, "upsh"), ("pos:eff", pos, "eff"), ("pos:jump", pos, "jump"),
                             ("neg:upsh", neg, "upsh"), ("neg:eff", neg, "eff"), ("neg:jump", neg, "jump"),
                             ("all:ret28", dh, "ret28"), ("all:eff", dh, "eff"), ("all:upsh", dh, "upsh")]:
            s, t, nn = reg(sub, x)
            tab.append(dict(h=h, test=name, slope=s, t=t, n=nn))
    out["slopes"] = pd.DataFrame(tab)
    d14 = d[d.h == 14].copy()
    d14["sgn"] = np.where(d14.ret28 > 0, "pos", "neg")
    d14["ut"] = d14.groupby("sgn")["upsh"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["lo", "mid", "hi"]))
    out["14d_by_sign_upsh_tercile"] = d14.groupby(["sgn", "ut"])["ex"].agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    d14["rt"] = pd.qcut(d14.ret28.rank(method="first"), 5, labels=False)
    out["14d_by_ret28_quintile"] = d14.groupby("rt").agg(ret28=("ret28", "mean"), ex=("ex", "mean"), n=("ex", "size"))
    p14 = d14[d14.ret28 > 0]
    out["pos14_by_trend_upsh_t"] = p14.groupby("trend").apply(lambda g: pd.Series(reg(g, "upsh"), index=["slope", "t", "n"]))
    out["pos14_by_agit_upsh_t"] = p14.groupby("agit").apply(lambda g: pd.Series(reg(g, "upsh"), index=["slope", "t", "n"]))
    out["pos14_by_coin_upsh_t"] = p14.groupby("coin").apply(lambda g: pd.Series(reg(g, "upsh"), index=["slope", "t", "n"]))
    out["pos14_by_year_upsh_t"] = p14.groupby("year").apply(lambda g: pd.Series(reg(g, "upsh"), index=["slope", "t", "n"]))
    out["14d_by_trend_ret28_t"] = d14.groupby("trend").apply(lambda g: pd.Series(reg(g, "ret28"), index=["slope", "t", "n"]))
    return out

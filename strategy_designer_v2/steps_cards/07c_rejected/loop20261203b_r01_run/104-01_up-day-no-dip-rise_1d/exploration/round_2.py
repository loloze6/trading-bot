def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o, h, l, c = b.open.values, b.high.values, b.low.values, b.close.values
            rng = pd.Series(h - l).rolling(20, min_periods=20).mean().values
            n = len(b)
            for i in range(n):
                if not (rng[i] > 0):
                    continue
                d = dict(coin=coin, w=w, pos=i, up=c[i] > o[i],
                         reg=(b.regime_trend.iat[i] == "choppy") and (b.regime_agitation.iat[i] == "agitated"),
                         dip=(o[i] - l[i]) / rng[i],
                         lowwick=(min(o[i], c[i]) - l[i]) / rng[i],
                         upwick=(h[i] - max(o[i], c[i])) / rng[i],
                         clv=(c[i] - l[i]) / (h[i] - l[i]) if h[i] > l[i] else np.nan,
                         body=(c[i] - o[i]) / rng[i],
                         day=pd.Timestamp(b.timestamp.iat[i]).normalize(),
                         year=pd.Timestamp(b.timestamp.iat[i]).year)
                for H in (1, 3, 5, 10):
                    d[f"r{H}"] = c[i + H] / c[i] - 1 if i + H < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    drift = {H: df[df.pos % H == 0][f"r{H}"].dropna().mean() for H in (1, 3, 5, 10)}
    sd = {H: df[df.pos % H == 0][f"r{H}"].dropna().std() for H in (1, 3, 5, 10)}

    def cases(sub, H):
        s = sub.dropna(subset=[f"r{H}"]).copy()
        s = s[s.pos % H == 0]
        s["ex"] = s[f"r{H}"] - drift[H]
        return s

    def daytt(s):
        g = s.groupby("day").ex.sum()
        n = len(s)
        m = s.ex.mean()
        se = np.sqrt((g - g.index.map(s.groupby("day").size()) * m).pow(2).sum()) / n
        return m / se if se > 0 else np.nan

    out = {}
    out["usual_move"] = pd.Series(sd)
    reg = df[df.reg]
    tab = []
    for side, lab in ((True, "up"), (False, "down")):
        for var in ("dip", "lowwick", "upwick", "clv", "body"):
            for H in (1, 3, 5, 10):
                s = cases(reg[reg.up == side], H).dropna(subset=[var])
                q = pd.qcut(s[var].rank(method="first"), 3, labels=["lo", "mid", "hi"])
                m = s.groupby(q).ex.mean()
                t = stats.ttest_ind(s[q == "hi"].ex, s[q == "lo"].ex, equal_var=False).statistic
                tab.append(dict(day=lab, var=var, H=H, n=len(s), lo=m["lo"], mid=m["mid"], hi=m["hi"],
                                t_hi_lo=t, spear=stats.spearmanr(s[var], s.ex).correlation))
    out["grid_terciles"] = pd.DataFrame(tab)

    # mean excess of regime days by side, grid cases, day-clustered t
    tab = []
    for side, lab in ((True, "up"), (False, "down")):
        for H in (1, 3, 5, 10):
            s = cases(reg[reg.up == side], H)
            tab.append(dict(day=lab, H=H, n=len(s), days=s.day.nunique(), mean_ex=s.ex.mean(), t_day=daytt(s)))
    out["side_means"] = pd.DataFrame(tab)

    # up days, upper wick terciles, 3d by coin and year
    s = cases(reg[reg.up], 3)
    s["q"] = pd.qcut(s.upwick.rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["upwick_coin"] = s.pivot_table(index="coin", columns="q", values="ex", aggfunc="mean")
    out["upwick_year"] = s.pivot_table(index="year", columns="q", values="ex", aggfunc="mean")
    # down days, lower wick terciles 5d/10d by coin
    s = cases(reg[~reg.up], 5)
    s["q"] = pd.qcut(s.lowwick.rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["down_lowwick5_coin"] = s.pivot_table(index="coin", columns="q", values="ex", aggfunc="mean")
    out["down_lowwick5_year"] = s.pivot_table(index="year", columns="q", values="ex", aggfunc="mean")

    # outside the regime, up days dip (context)
    tab = []
    nreg = df[~df.reg]
    for H in (1, 3, 5):
        s = cases(nreg[nreg.up], H)
        q = pd.qcut(s.dip.rank(method="first"), 3, labels=["lo", "mid", "hi"])
        m = s.groupby(q).ex.mean()
        t = stats.ttest_ind(s[q == "lo"].ex, s[q == "hi"].ex, equal_var=False).statistic
        tab.append(dict(H=H, n=len(s), shallow=m["lo"], deep=m["hi"], t_shallow_deep=t))
    out["outside_up_dip"] = pd.DataFrame(tab)
    return out

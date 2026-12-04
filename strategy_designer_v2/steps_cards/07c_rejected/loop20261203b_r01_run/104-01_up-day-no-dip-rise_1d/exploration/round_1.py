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
                d = dict(coin=coin, w=w, pos=i, up=c[i] > o[i],
                         reg=(b.regime_trend.iat[i] == "choppy") and (b.regime_agitation.iat[i] == "agitated"),
                         dip=(o[i] - l[i]) / rng[i] if rng[i] > 0 else np.nan,
                         clv=(c[i] - l[i]) / (h[i] - l[i]) if h[i] > l[i] else np.nan,
                         body=(c[i] - o[i]) / rng[i] if rng[i] > 0 else np.nan,
                         year=pd.Timestamp(b.timestamp.iat[i]).year)
                for H in (1, 3, 5, 10):
                    d[f"r{H}"] = c[i + H] / c[i] - 1 if i + H < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    # drift per horizon over all bars, non-overlapping
    drift = {}
    for H in (1, 3, 5, 10):
        g = df[df.pos % H == 0][f"r{H}"].dropna()
        drift[H] = g.mean()
    out = {}
    out["drift"] = pd.Series(drift)
    reg = df[df.reg].copy()
    out["reg_counts"] = pd.Series({"bars": len(reg), "up": int(reg.up.sum())})

    def cases(sub, H):
        s = sub.dropna(subset=[f"r{H}", "dip"]).copy()
        s["cell"] = s.pos // H
        s = s.drop_duplicates(["coin", "w", "cell"])
        s["ex"] = s[f"r{H}"] - drift[H]
        return s

    tab = []
    for side in (True, False):
        for H in (1, 3, 5, 10):
            s = cases(reg[reg.up == side], H)
            s["q"] = pd.qcut(s.dip.rank(method="first"), 3, labels=["shallow", "mid", "deep"])
            g = s.groupby("q").ex
            sh, dp = s[s.q == "shallow"].ex, s[s.q == "deep"].ex
            t = stats.ttest_ind(sh, dp, equal_var=False).statistic
            tab.append(dict(up=side, H=H, n=len(s), all_mean=s.ex.mean(),
                            all_t=s.ex.mean() / s.ex.std() * np.sqrt(len(s)),
                            shallow=g.mean()["shallow"], mid=g.mean()["mid"], deep=g.mean()["deep"],
                            t_sh_minus_deep=t,
                            spear=stats.spearmanr(s.dip, s.ex).correlation))
    out["by_dip_terciles"] = pd.DataFrame(tab)

    # close location and body on up days, H=3 and 5
    tab = []
    for H in (3, 5, 10):
        s = cases(reg[reg.up], H)
        for var in ("clv", "body"):
            s2 = s.dropna(subset=[var])
            q = pd.qcut(s2[var].rank(method="first"), 3, labels=["low", "mid", "high"])
            m = s2.groupby(q).ex.mean()
            t = stats.ttest_ind(s2[q == "high"].ex, s2[q == "low"].ex, equal_var=False).statistic
            tab.append(dict(H=H, var=var, low=m["low"], mid=m["mid"], high=m["high"], t_high_low=t, n=len(s2)))
    out["up_clv_body"] = pd.DataFrame(tab)

    # all regime days vs down days vs up days, 3-day
    s = cases(reg, 3)
    out["reg_3d_by_up"] = s.groupby("up").ex.agg(["mean", "count", "std"])
    # shallow-deep by coin and year (up days, H=3)
    s = cases(reg[reg.up], 3)
    s["q"] = pd.qcut(s.dip.rank(method="first"), 3, labels=["shallow", "mid", "deep"])
    out["coin_q"] = s.pivot_table(index="coin", columns="q", values="ex", aggfunc="mean")
    out["year_q"] = s.pivot_table(index="year", columns="q", values="ex", aggfunc="mean")
    out["year_n"] = s.groupby("year").size()
    return out

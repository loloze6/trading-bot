def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            prior_low = c.shift(1).rolling(30, min_periods=30).min()
            depth = (c / prior_low - 1)  # negative when broken
            ret1d = c.pct_change()
            ret5d_past = c / c.shift(5) - 1
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, fa=bool(fa.iloc[i]),
                                     depth=depth.iloc[i], r=c.iloc[i + h] / c.iloc[i] - 1,
                                     r1=ret1d.iloc[i], p5=ret5d_past.iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows).dropna(subset=["depth", "r"])
    df["case"] = df["depth"] < 0
    out = {}
    # by horizon, falling agitated: cases vs others; and all bars
    res = []
    for h in (1, 3, 5, 10):
        for scope in ("fa", "all"):
            d = df[(df.h == h) & (df.fa if scope == "fa" else True)]
            a = d[d.case].r; o = d[~d.case].r
            t = stats.ttest_ind(a, o, equal_var=False).statistic if len(a) > 2 else np.nan
            ta = a.mean() / (a.std() / np.sqrt(len(a))) if len(a) > 2 else np.nan
            res.append(dict(h=h, scope=scope, n_case=len(a), case_mean=a.mean(), t_case=ta,
                            n_oth=len(o), oth_mean=o.mean(), welch=t))
    out["horizon_compare"] = pd.DataFrame(res)
    d3 = df[(df.h == 3) & df.fa]
    out["fa_h3_by_coin"] = d3.groupby(["coin", "case"]).r.agg(["count", "mean"]).unstack()
    out["fa_h3_by_year"] = d3.groupby(["year", "case"]).r.agg(["count", "mean"]).unstack()
    # others in fa: near-low vs far from low (depth bucket for non-cases)
    d3o = d3.copy()
    d3o["bucket"] = pd.cut(d3o.depth, [-1, -0.05, -0.0001, 0.05, 0.15, 0.3, 10])
    out["fa_h3_by_depth"] = d3o.groupby("bucket").r.agg(["count", "mean", "median"])
    for h in (5, 10):
        dd = df[(df.h == h) & df.fa].copy()
        dd["bucket"] = pd.cut(dd.depth, [-1, -0.05, -0.0001, 0.05, 0.15, 0.3, 10])
        out[f"fa_h{h}_by_depth"] = dd.groupby("bucket").r.agg(["count", "mean", "median"])
    # cases split by same-day return (sharp drop vs grind)
    c3 = d3[d3.case].copy()
    c3["r1q"] = pd.qcut(c3.r1, 3, duplicates="drop")
    out["cases_h3_by_day_ret"] = c3.groupby("r1q").r.agg(["count", "mean"])
    out["cases_h3_by_past5"] = c3.groupby(pd.qcut(c3.p5, 3, duplicates="drop")).r.agg(["count", "mean"])
    return out

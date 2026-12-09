import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    dayrows = []
    me_rows = []
    for coin, wins in bars.items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            allr.extend(list(c[1:] / c[:-1] - 1))
        mu1 = np.mean(allr)
        d3 = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 3, 3)
            d3.extend(list(c[idx + 3] / c[idx] - 1))
        mu3 = np.mean(d3)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].values
            n = len(b)
            is_me = ((ts + pd.Timedelta(days=1)).dt.day == 1).values
            dom = ts.dt.day.values
            for i in range(1, n):
                code = "last" if is_me[i] else ("d1" if dom[i] == 1 else ("d2" if dom[i] == 2 else ("d3" if dom[i] == 3 else "other")))
                dayrows.append((coin, w, str(ts.iat[i].date()), ts.iat[i].year, code, c[i] / c[i-1] - 1 - mu1))
            for i in np.where(is_me)[0]:
                if i + 3 < n and i - 20 >= 0:
                    x3 = c[i+3] / c[i] - 1 - mu3
                    r20 = c[i] / c[i-20] - 1
                    vol20 = np.std(c[i-19:i+1] / c[i-20:i] - 1)
                    me_rows.append((coin, w, str(ts.iat[i].date()), x3, r20, r20 / (vol20 * np.sqrt(20)) if vol20 > 0 else np.nan,
                                    b["regime_trend"].iat[i], b["regime_agitation"].iat[i]))
    dd = pd.DataFrame(dayrows, columns=["coin","w","day","year","code","ex"])
    me = pd.DataFrame(me_rows, columns=["coin","w","day","x3","r20","z20","trend","agit"])
    out = {}
    # day-clustered: per calendar day, mean ex over coins; compare turn days (last,d1,d2,d3) vs other
    dd["turn"] = dd["code"] != "other"
    g = dd.groupby(["day","turn"])["ex"].mean().reset_index()
    a, o = g[g.turn]["ex"], g[~g.turn]["ex"]
    out["turn_vs_other_dayclustered"] = pd.DataFrame({"days":[len(a),len(o)],"mean":[a.mean(),o.mean()],"median":[a.median(),o.median()]}, index=["turn","other"])
    out["welch_t_dayclustered"] = float(stats.ttest_ind(a, o, equal_var=False).statistic)
    gc = dd.groupby(["day","code"])["ex"].mean().reset_index()
    out["by_code_dayclustered"] = gc.groupby("code")["ex"].agg(days="size", mean="mean", median="median",
        t=lambda s: s.mean() / (s.std(ddof=1) / np.sqrt(len(s))))
    gw = dd.groupby(["w","day","turn"])["ex"].mean().reset_index()
    out["turn_minus_other_by_window"] = gw.groupby(["w","turn"])["ex"].mean().unstack().assign(diff=lambda x: x[True]-x[False])
    gy = dd.groupby(["year","day","turn"])["ex"].mean().reset_index()
    out["turn_minus_other_by_year"] = gy.groupby(["year","turn"])["ex"].mean().unstack().assign(diff=lambda x: x[True]-x[False])
    # first three days after month-end, x3, graded by prior 20-day move
    me["q"] = pd.qcut(me["z20"].rank(method="first"), 5, labels=False)
    out["x3_by_prior20_quintile"] = me.groupby("q").agg(n=("x3","size"), z20=("z20","mean"), r20=("r20","mean"), x3=("x3","mean"))
    out["spearman_z20_x3"] = float(stats.spearmanr(me["z20"], me["x3"], nan_policy="omit").correlation)
    gd = me.groupby("day")["x3"].mean()
    out["x3_all_dayclustered"] = pd.Series({"cases": len(me), "days": len(gd), "mean": gd.mean(),
                                            "t": gd.mean() / (gd.std(ddof=1) / np.sqrt(len(gd)))})
    out["x3_by_regime"] = me.groupby(["trend"])["x3"].agg(["size","mean","median"])
    return out

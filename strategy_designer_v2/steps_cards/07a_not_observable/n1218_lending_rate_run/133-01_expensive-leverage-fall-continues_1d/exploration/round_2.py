def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    recs = []
    grid_all = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            r = b["bitfinex_usd_lending"]
            m = r.abs().shift(1).rolling(90, min_periods=22).mean()
            z = r * 10 / m
            c = b["close"]
            ret3 = c / c.shift(3) - 1
            fwd5 = c.shift(-5) / c - 1
            sit = (z >= 10) & (ret3 < 0)
            ts = pd.to_datetime(b["timestamp"])
            idx = np.arange(0, len(b), 5)
            for i in idx:
                if pd.isna(fwd5.iloc[i]):
                    continue
                grid_all.append({"coin": coin, "ret": fwd5.iloc[i]})
                if sit.iloc[i]:
                    recs.append({"coin": coin, "window": w, "day": ts.iloc[i].normalize(),
                                 "year": ts.iloc[i].year, "fwd": fwd5.iloc[i],
                                 "excess": z.iloc[i] / 10 - 1, "fall": -ret3.iloc[i]})
    g = pd.DataFrame(grid_all)
    drift = g.groupby("coin")["ret"].mean()
    sd = g.groupby("coin")["ret"].std()
    d = pd.DataFrame(recs)
    d["unusual"] = -(d["fwd"] - d["coin"].map(drift))
    d["total"] = -d["fwd"]
    d["strength"] = d["unusual"] / d["coin"].map(sd)
    per_day = d.groupby("day")["unusual"].apply(lambda x: (x).sum())
    nd = len(per_day)
    mean_u = d["unusual"].mean()
    dev = d.groupby("day")["unusual"].apply(lambda x: (x - mean_u).sum())
    se = np.sqrt((dev ** 2).sum()) / len(d)
    out["cases_summary"] = pd.Series({"cases": len(d), "case_days": nd,
                                      "mean_unusual": mean_u, "t_by_day": mean_u / se,
                                      "mean_total": d["total"].mean(),
                                      "mean_strength": d["strength"].mean(),
                                      "sd_unusual": d["unusual"].std()})
    out["cases_by_coin"] = d.groupby("coin")["unusual"].agg(["count", "mean"])
    out["cases_by_year"] = d.groupby("year")["unusual"].agg(["count", "mean"])
    d["score"] = d["excess"].rank(pct=True) + d["fall"].rank(pct=True)
    med = d["score"].median()
    hi = d.loc[d["score"] > med, "unusual"]; lo = d.loc[d["score"] <= med, "unusual"]
    out["graded_split"] = pd.Series({"hi_mean": hi.mean(), "lo_mean": lo.mean(), "diff": hi.mean() - lo.mean(),
                                     "welch_t": stats.ttest_ind(hi, lo, equal_var=False).statistic})
    return out

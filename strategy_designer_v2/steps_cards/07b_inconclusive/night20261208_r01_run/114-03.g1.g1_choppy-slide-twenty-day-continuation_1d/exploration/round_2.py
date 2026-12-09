def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        r10 = []
        for w, df in wins.items():
            c = df["close"].values
            for i in range(0, len(c) - 10, 10):
                r10.append(c[i + 10] / c[i] - 1)
        m10 = np.mean(r10)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            tr = df["regime_trend"].values
            ag = df["regime_agitation"].values
            ts = pd.to_datetime(df["timestamp"])
            prev = []; last = "none"; age = []; run = 0
            for k, t in enumerate(tr):
                prev.append(last)
                if t in ("rising", "falling"):
                    last = t
                run = run + 1 if (k > 0 and tr[k - 1] == t) else 1
                age.append(run)
            for i in range(0, len(c) - 10, 10):
                if i < 20:
                    continue
                d = {"coin": coin, "day": ts[i].normalize(), "year": ts[i].year, "tr": tr[i], "ag": ag[i],
                     "prev": prev[i], "age": age[i], "p20": c[i] / c[i - 20] - 1,
                     "x10": c[i + 10] / c[i] - 1 - m10, "fc": df["forecast"].iloc[i],
                     "pos": df["postRebalance_current_allocation"].iloc[i]}
                rows.append(d)
    g = pd.DataFrame(rows)
    def summ(s):
        s = s.dropna(subset=["x10", "p20"])
        if len(s) < 5:
            return pd.Series({"n": len(s)})
        day = s.groupby("day")["x10"].sum()
        t = day.mean() / (day.std(ddof=1) / np.sqrt(len(day)))
        day2 = (s.assign(v=-np.sign(s.p20) * s.x10)).groupby("day")["v"].sum()
        t2 = day2.mean() / (day2.std(ddof=1) / np.sqrt(len(day2)))
        return pd.Series({"n": len(s), "days": len(day), "mean_x10": s.x10.mean(), "t_mean": t,
                          "corr_p20_x10": s[["p20", "x10"]].corr().iloc[0, 1],
                          "follow_sign_mean": (np.sign(s.p20) * s.x10).mean(), "follow_t": -t2})
    out = {}
    ch = g[g.tr == "choppy"].copy()
    ch["q"] = pd.qcut(ch.p20, 5, labels=["fall_big", "fall", "mid", "rise", "rise_big"])
    out["choppy by p20 quintile"] = ch.groupby("q").apply(summ)
    out["choppy all"] = summ(ch)
    out["choppy by agitation"] = ch.groupby("ag").apply(summ)
    out["choppy by prev trend"] = ch.groupby("prev").apply(summ)
    out["choppy falls only by agitation"] = ch[ch.p20 < 0].groupby("ag").apply(summ)
    out["choppy by year"] = ch.groupby("year").apply(summ)
    fa = g[g.tr == "falling"].copy()
    fa["agebin"] = pd.cut(fa.age, [0, 40, 80, 2000], labels=["young<40", "40-80", "old>80"])
    out["falling by age (x10 mean, negative = falls)"] = fa.groupby("agebin").apply(summ)
    out["all regimes"] = g.groupby("tr").apply(summ)
    return out

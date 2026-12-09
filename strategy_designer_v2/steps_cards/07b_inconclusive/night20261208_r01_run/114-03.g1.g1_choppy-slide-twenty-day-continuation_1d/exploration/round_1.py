def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # coin mean returns per horizon over all windows
        means = {}
        for h in (5, 10, 20):
            r = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    r.append(c[i + h] / c[i] - 1)
            means[h] = np.mean(r) if r else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            tr = df["regime_trend"].values
            ag = df["regime_agitation"].values
            ts = pd.to_datetime(df["timestamp"])
            # previous non-choppy trend label within window
            prev = []
            last = "none"
            for t in tr:
                if t in ("rising", "falling"):
                    last = t
                prev.append(last)
            for i in range(20, len(c) - 10, 10):
                if tr[i] != "choppy":
                    continue
                p20 = c[i] / c[i - 20] - 1
                p5 = c[i] / c[i - 5] - 1
                d = {"coin": coin, "win": w, "day": ts[i].normalize(), "year": ts[i].year,
                     "p20": p20, "p5": p5, "ag": ag[i], "prev": prev[i],
                     "pos": df["postRebalance_current_allocation"].iloc[i], "fc": df["forecast"].iloc[i]}
                for h in (5, 10, 20):
                    if i + h < len(c):
                        d["f%d" % h] = c[i + h] / c[i] - 1
                        d["x%d" % h] = d["f%d" % h] - means[h]
                    else:
                        d["f%d" % h] = np.nan; d["x%d" % h] = np.nan
                rows.append(d)
    g = pd.DataFrame(rows)
    def summ(sub, col="x10"):
        s = sub.dropna(subset=[col])
        if len(s) < 3:
            return pd.Series({"n": len(s)})
        day = s.groupby("day")[col].sum()
        # short-side excess: negative of x
        m = -s[col].mean()
        t = -day.mean() / (day.std(ddof=1) / np.sqrt(len(day))) if len(day) > 2 else np.nan
        return pd.Series({"n": len(s), "days": len(day), "short_excess_mean": m, "t": t,
                          "raw_fwd_mean": s[col.replace("x", "f")].mean()})
    out = {}
    fall = g[g.p20 < 0].copy()
    out["all choppy grid, fall vs rise 20d"] = pd.DataFrame({"fall": summ(fall), "rise": summ(g[g.p20 >= 0])})
    fall["q"] = pd.qcut(fall.p20, 4, labels=["deepest", "q2", "q3", "shallow"])
    out["fall by depth quartile (x10)"] = fall.groupby("q").apply(summ)
    out["fall by horizon"] = pd.DataFrame({h: summ(fall, "x%d" % h) for h in (5, 10, 20)})
    out["fall by agitation"] = fall.groupby("ag").apply(summ)
    out["fall by previous trend"] = fall.groupby("prev").apply(summ)
    out["fall by coin"] = fall.groupby("coin").apply(summ)
    out["fall by year"] = fall.groupby("year").apply(summ)
    out["fall by 5d also down"] = fall.groupby(fall.p5 < 0).apply(summ)
    out["corr p20 vs x10 (fall)"] = float(fall[["p20", "x10"]].dropna().corr().iloc[0, 1])
    out["corr p20 vs x10 (all choppy)"] = float(g[["p20", "x10"]].dropna().corr().iloc[0, 1])
    out["rise by quartile (x10, short sign)"] = g[g.p20 >= 0].assign(q=lambda d: pd.qcut(d.p20, 4, labels=["small", "q2", "q3", "large"])).groupby("q").apply(summ)
    return out

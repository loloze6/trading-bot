def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            allr.append(pd.Series(b["close"].astype(float).values).pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            sd30 = r.rolling(30).std()
            z = r / sd.shift(1)
            tr60 = c / c.shift(60) - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "r": r, "z": z, "sd30": sd30,
                "tr60": tr60,
                "next1": c.shift(-1) / c - 1 - mu,
                "z_prev": z.shift(1),
                "r5": c / c.shift(5) - 1,
                "r5s": (c / c.shift(5) - 1) / (sd * np.sqrt(5)),
                "yr": ts.dt.year, "dayk": ts.dt.floor("D").astype("int64") // 86400_000_000_000,
                "wd": ts.dt.dayofweek,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "book": b["postRebalance_total_value"].astype(float),
            })
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    D["agit"] = np.where(D["sd30"] > D.groupby("coin")["sd30"].transform("median"), "agit", "calm")
    D.loc[D["sd30"].isna(), "agit"] = "na"
    D["tr"] = np.where(D.tr60 > .1, "rising", np.where(D.tr60 < -.1, "falling", np.where(D.tr60.notna(), "choppy", "na")))
    def summ(x):
        x = x.dropna(); n = len(x)
        return pd.Series({"n": n, "mean%": 100 * x.mean() if n else np.nan,
                          "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    def dayt(g):
        s = g.dropna(subset=["next1"]).groupby("dayk")["next1"].sum()
        n = len(s)
        return pd.Series({"days": n, "t_day": s.mean() / (s.std() / np.sqrt(n)) if n > 2 else np.nan})
    out = {}
    F = D[D.tr == "falling"].copy()
    F["r5q"] = F.groupby("coin")["r5"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    q1 = F[F.r5q == 1]
    out["falling r5 q1: by year"] = q1.groupby("yr")["next1"].apply(summ).unstack()
    out["falling r5 q1: by coin"] = q1.groupby("coin")["next1"].apply(summ).unstack()
    out["falling r5 q1: day-clustered t"] = dayt(q1)
    out["falling r5 q1: by agitation"] = q1.groupby("agit")["next1"].apply(summ).unstack()
    F["r5sb"] = pd.cut(F["r5s"], [-np.inf, -1.5, -1, -0.5, 0, 0.5, 1, np.inf])
    out["falling next1 by scaled 5d ret"] = F.groupby("r5sb", observed=True)["next1"].apply(summ).unstack()
    out["falling corr r5s vs next1"] = pd.Series(stats.spearmanr(F["r5s"], F["next1"], nan_policy="omit"), index=["rho", "p"])
    # day-two after spike, falling: graded, by agitation, by year, day-clustered
    S = D[(D.tr == "falling") & (D.z_prev >= 1)].copy()
    S["zpb"] = pd.cut(S["z_prev"], [1, 1.5, 2, 3, np.inf])
    out["falling day2 by spike size"] = S.groupby("zpb", observed=True)["next1"].apply(summ).unstack()
    S2 = S[S.z_prev >= 2]
    out["falling day2 z>=2 by agitation"] = S2.groupby("agit")["next1"].apply(summ).unstack()
    out["falling day2 z>=2 by year"] = S2.groupby("yr")["next1"].apply(summ).unstack()
    out["falling day2 z>=2 day-clustered"] = dayt(S2)
    out["falling day2 z>=2: day1 sign"] = S2.assign(d1=np.where(S2.r > 0, "day1 up", "day1 down")).groupby("d1")["next1"].apply(summ).unstack()
    # all profiles: day2 after spike by trend x agitation
    A = D[(D.z_prev >= 2) & (D.tr != "na") & (D.agit != "na")]
    out["day2 z>=2 by trend x agit"] = A.groupby(["tr", "agit"])["next1"].apply(summ).unstack()
    # choppy agitated: next1 by z
    C = D[(D.tr == "choppy")]
    C = C.assign(zb=pd.cut(C["z"], [-np.inf, -1, 0, 1, np.inf]))
    out["choppy next1 by z x agit"] = C.groupby(["agit", "zb"], observed=True)["next1"].apply(summ).unstack()
    out["weekday by year: fri minus mon"] = D.groupby("yr").apply(lambda g: 100 * (g.loc[g.wd == 4, "next1"].mean() - g.loc[g.wd == 0, "next1"].mean()))
    return out

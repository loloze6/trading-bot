def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs), np.std(rs)) if rs else (0, 1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            ats = b["volume"] / b["trade_count"].replace(0, np.nan)
            r = ats / ats.rolling(30, min_periods=30).mean()
            tc = b["trade_count"] / b["trade_count"].rolling(30, min_periods=30).mean()
            above = (r > 1).astype(int)
            run = above.groupby((above == 0).cumsum()).cumsum()
            exc = (r - 1).where(r > 1, 0)
            runexc = exc.groupby((above == 0).cumsum()).cumsum()
            ret3 = b["close"] / b["close"].shift(3) - 1
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for i in range(0, len(c) - h, h):
                    if np.isnan(ret3.iloc[i]) or np.isnan(r.iloc[i]):
                        continue
                    s = np.sign(ret3.iloc[i])
                    if s == 0:
                        continue
                    fr = c[i + h] / c[i] - 1
                    m, sd = drift[(coin, h)]
                    rows.append(dict(coin=coin, win=w, h=h, day=ts.iloc[i].normalize(),
                                     year=ts.iloc[i].year, sign=s, run=run.iloc[i],
                                     runexc=runexc.iloc[i], r=r.iloc[i], tc=tc.iloc[i],
                                     absret3=abs(ret3.iloc[i]),
                                     sx=s * (fr - m), sxs=s * (fr - m) / sd,
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)

    def summ(g):
        d = g.groupby("day")["sx"].sum()
        n = len(g)
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) * (len(d) / n) ** 0 if len(d) > 2 else np.nan
        # t of mean with day-clustering
        m = g["sx"].mean()
        se = np.sqrt((d - d.index.map(g.groupby("day").size()).values * m).pow(2).sum()) / n
        return pd.Series(dict(n=n, days=len(d), mean_pct=100 * m, t=m / se if se > 0 else np.nan,
                              strength=g["sxs"].mean()))

    out = {}
    df["sit_large"] = df["run"] >= 3
    df["sit_crowd"] = (df["tc"] > 1.5) & (df["r"] < 1)
    df["grp"] = np.where(df["sit_large"], "large_run>=3", np.where(df["sit_crowd"], "crowd_tc>1.5_r<1", "other"))
    out["by_group_h"] = df.groupby(["h", "grp"]).apply(summ)
    L = df[df.sit_large]
    out["large_by_side_h"] = L.groupby(["h", "sign"]).apply(summ)
    L5 = L[L.h == 5].copy()
    L5["q"] = pd.qcut(L5["runexc"], 3, labels=["lo", "mid", "hi"])
    out["large5_by_excess_tercile"] = L5.groupby("q").apply(summ)
    out["large5_by_trend"] = L5.groupby("trend").apply(summ)
    out["large5_by_agit"] = L5.groupby("agit").apply(summ)
    out["large5_by_coin"] = L5.groupby("coin").apply(summ)
    out["large5_by_year"] = L5.groupby("year").apply(summ)
    A5 = df[df.h == 5].copy()
    A5["rq"] = pd.qcut(A5["r"], 5, labels=False)
    out["all5_by_r_quintile"] = A5.groupby("rq").apply(summ)
    A5["tq"] = pd.qcut(A5["tc"], 5, labels=False)
    out["all5_by_tc_quintile"] = A5.groupby("tq").apply(summ)
    C = df[df.sit_crowd]
    out["crowd_by_side_h"] = C.groupby(["h", "sign"]).apply(summ)
    return out

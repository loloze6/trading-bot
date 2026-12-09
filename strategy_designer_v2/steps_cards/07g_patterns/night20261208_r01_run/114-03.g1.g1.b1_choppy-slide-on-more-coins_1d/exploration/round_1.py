def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(b)
            tr = b["regime_trend"].astype(str).values
            ag = b["regime_agitation"].astype(str).values
            # age of current trend state (in bars, within window, capped by window start)
            age = np.zeros(n); prev = np.array([""]*n, dtype=object)
            last_other = ""
            for i in range(n):
                if i > 0 and tr[i] == tr[i-1]:
                    age[i] = age[i-1] + 1; prev[i] = prev[i-1]
                else:
                    age[i] = 0; prev[i] = tr[i-1] if i > 0 else "start"
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            vol20 = pd.Series(r1).rolling(20).std().values
            for i in range(0, n - H, H):
                if i < 20:
                    continue
                rows.append(dict(coin=coin, w=w, ts=b["timestamp"].iloc[i],
                                 fwd=c[i+H]/c[i]-1, past20=c[i]/c[i-20]-1,
                                 past5=c[i]/c[i-5]-1, tr=tr[i], ag=ag[i], age=age[i],
                                 prev=prev[i], vol20=vol20[i],
                                 fc=b["forecast"].iloc[i], alloc=b["postRebalance_current_allocation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["sd"] = df.groupby("coin")["fwd"].transform("std")
    df["z"] = df["ex"] / df["sd"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    def summ(g):
        dd = g.groupby("day")["ex"].sum()
        nd = len(dd)
        m = g["ex"].mean()
        t = g["ex"].sum() / (dd.std(ddof=1) * np.sqrt(nd)) if nd > 2 else np.nan
        return pd.Series(dict(n=len(g), days=nd, mean_ex=m, t=t, mean_fwd=g["fwd"].mean(), mean_z=g["z"].mean()))
    out = {}
    out["by regime"] = df.groupby(["tr", "ag"]).apply(summ)
    df["p20q"] = df.groupby("tr")["past20"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["regime x past20 quintile"] = df[df.tr.isin(["choppy", "falling", "rising"])].groupby(["tr", "p20q"]).apply(summ)
    df["agebin"] = pd.cut(df["age"], [-1, 20, 40, 80, 160, 10000], labels=["0-20", "21-40", "41-80", "81-160", "160+"])
    out["falling by age"] = df[df.tr == "falling"].groupby("agebin").apply(summ)
    out["choppy by age"] = df[df.tr == "choppy"].groupby("agebin").apply(summ)
    out["choppy by prev state"] = df[df.tr == "choppy"].groupby("prev").apply(summ)
    df["volq"] = df.groupby("coin")["vol20"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["choppy x volq"] = df[df.tr == "choppy"].groupby("volq").apply(summ)
    df["p5q"] = pd.qcut(df["past5"], 5, labels=False)
    out["all x past5 quintile"] = df.groupby("p5q").apply(summ)
    df["wd"] = pd.to_datetime(df["ts"]).dt.weekday
    out["choppy by year"] = df[df.tr == "choppy"].groupby(pd.to_datetime(df["ts"]).dt.year).apply(summ)
    return out

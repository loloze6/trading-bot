def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        # drift: mean 5-bar return over all windows, non-overlapping
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift = np.mean(allr) if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            oc = b[[f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]]
            o3 = oc / oc.shift(3) - 1
            nvalid = o3.notna().sum(axis=1)
            share_up = (o3 > 0).sum(axis=1) / nvalid.replace(0, np.nan)
            mean_o3 = o3.mean(axis=1)
            r3 = c / c.shift(3) - 1
            r1 = c / c.shift(1) - 1
            fwd = c.shift(-H) / c - 1
            idx = np.arange(0, len(b), H)
            for i in idx:
                if i < 3 or pd.isna(fwd.iloc[i]) or nvalid.iloc[i] < 3:
                    continue
                rows.append(dict(coin=coin, w=w, day=str(b["timestamp"].iloc[i])[:10],
                                 year=str(b["timestamp"].iloc[i])[:4],
                                 r3=r3.iloc[i], share=share_up.iloc[i], mo3=mean_o3.iloc[i],
                                 ex=fwd.iloc[i] - drift, fwd=fwd.iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["rel3"] = df["r3"] - df["mo3"]
    df["up"] = np.where(df["r3"] > 0, "coin_up", "coin_down")
    df["sb"] = pd.cut(df["share"], [-0.01, 0.3, 0.7, 1.01], labels=["few_up", "split", "most_up"])

    def summ(g):
        d = g.groupby("day")["ex"].sum()
        m = g["ex"].mean()
        se = g["ex"].std() / np.sqrt(len(g)) if len(g) > 1 else np.nan
        t = d.mean() / (d.std() / np.sqrt(len(d))) if len(d) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=len(d), mean_ex=m, t_day=t))

    out = {}
    out["by_side_share"] = df.groupby(["up", "sb"]).apply(summ)
    out["by_trend_side_share"] = df.groupby(["trend", "up", "sb"]).apply(summ)
    out["by_agit_side_share"] = df.groupby(["agit", "up", "sb"]).apply(summ)
    # relative move (coin vs others) quintiles -> next 5d
    df["relq"] = pd.qcut(df["rel3"], 5, labels=False)
    out["rel3_quintile"] = df.groupby("relq").apply(summ)
    out["rel3_quintile_by_trend"] = df.groupby(["trend", "relq"]).apply(summ)
    # market 3d move quintiles (mo3) -> next 5d
    df["moq"] = pd.qcut(df["mo3"], 5, labels=False)
    out["mkt3_quintile"] = df.groupby("moq").apply(summ)
    out["mkt3_quintile_by_trend"] = df.groupby(["trend", "moq"]).apply(summ)
    # correlations
    out["spearman_rel3_ex"] = float(stats.spearmanr(df["rel3"], df["ex"], nan_policy="omit")[0])
    out["spearman_mo3_ex"] = float(stats.spearmanr(df["mo3"], df["ex"], nan_policy="omit")[0])
    out["n_cases"] = len(df)
    # book: largest gains/losses days context
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin))
    D = pd.concat(dd)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book_by_weekday"] = D.groupby("wd")["book_return"].agg(["mean", "count"])
    out["book_by_year"] = D.assign(y=pd.to_datetime(D["day"]).dt.year).groupby("y")["book_return"].agg(["mean", "count"])
    return out

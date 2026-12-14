def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    horizons = [3, 5, 10, 20]
    drift = {}
    rows = []
    for coin, wins in bars.items():
        for h in horizons:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            dist = (c / c.rolling(20).mean() - 1) / sd          # distance from 20d average in daily swings
            z5 = (c / c.shift(5) - 1) / (sd * np.sqrt(5))       # 5-day stretch
            hi20 = (c / c.rolling(20).max() - 1) / sd           # depth under 20d high
            reg = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            # days since regime started
            grp = (reg != reg.shift()).cumsum()
            age = reg.groupby(grp).cumcount()
            year = pd.to_datetime(df["timestamp"]).dt.year
            for h in horizons:
                fwd = (c.shift(-h) / c - 1).values
                for i in np.arange(0, len(c) - h, h):
                    if reg.iloc[i] and not np.isnan(dist.iloc[i]):
                        rows.append(dict(coin=coin, h=h, dist=dist.iloc[i], z5=z5.iloc[i], hi20=hi20.iloc[i],
                                         age=age.iloc[i], fwd=fwd[i], ex=fwd[i] - drift[(coin, h)],
                                         year=year.iloc[i]))
    d = pd.DataFrame(rows)
    def summ(g):
        x = g["ex"]
        return pd.Series(dict(n=len(x), mean_ex=x.mean(), mean_fwd=g["fwd"].mean(),
                              t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan,
                              share_up=(g["fwd"] > 0).mean()))
    out = {}
    for var in ["dist", "z5", "hi20"]:
        d["q"] = d.groupby("h")[var].transform(lambda s: pd.qcut(s, 4, labels=False, duplicates="drop"))
        out[f"{var}_quartiles"] = d[d.h.isin([5, 10])].groupby(["h", "q"]).apply(summ)
        out[f"{var}_spearman"] = d.groupby("h").apply(lambda g: pd.Series(dict(
            n=len(g), rho=stats.spearmanr(g[var], g["ex"], nan_policy="omit")[0],
            p=stats.spearmanr(g[var], g["ex"], nan_policy="omit")[1])))
    d["agebin"] = pd.cut(d["age"], [-1, 10, 30, 60, 1000], labels=["0-10", "11-30", "31-60", "60+"])
    out["age_h5_h10"] = d[d.h.isin([5, 10])].groupby(["h", "agebin"]).apply(summ)
    out["all_by_h"] = d.groupby("h").apply(summ)
    return out

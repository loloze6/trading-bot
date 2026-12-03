import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            low30 = c.rolling(30, min_periods=30).min()
            dist = (c / low30 - 1) * 100
            r30 = (c / c.shift(30) - 1) * 100
            r60 = (c / c.shift(60) - 1) * 100
            r1 = (c / c.shift(1) - 1) * 100
            dr = c.pct_change()
            vol30 = dr.rolling(30, min_periods=20).std()
            volpct = vol30.rolling(365, min_periods=120).apply(lambda x: (x <= x[-1]).mean(), raw=True)
            vrel = v / v.rolling(30, min_periods=20).mean()
            lvrel = np.log(vrel)
            v5 = v.rolling(5).mean() / v.rolling(30, min_periods=20).mean()
            rngrel = ((h - l) / c) / vol30
            fwd5 = c.shift(-5) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b), 5):
                if np.isnan(fwd5.iloc[i]): continue
                rows.append(dict(coin=coin, w=w, wn=int(w[1:]), f5=fwd5.iloc[i], dist=dist.iloc[i], r30=r30.iloc[i],
                                 r60=r60.iloc[i], r1=r1.iloc[i], volpct=volpct.iloc[i], lvrel=lvrel.iloc[i],
                                 v5=np.log(v5.iloc[i]), rngrel=rngrel.iloc[i], day=ts.iloc[i].normalize(),
                                 wd=ts.iloc[i].dayofweek))
    df = pd.DataFrame(rows)
    drift = df.groupby("coin")["f5"].mean()
    df["ex"] = (df["f5"] - df["coin"].map(drift)) * 100
    df["trend"] = np.where(df["r60"] > 10, "rising", np.where(df["r60"] < -10, "falling", "choppy"))
    df.loc[df["r60"].isna(), "trend"] = np.nan
    df["agit"] = np.where(df["volpct"] > 0.5, "agitated", "calm")
    df.loc[df["volpct"].isna(), "agit"] = np.nan

    def creg(d, x):
        d = d.dropna(subset=[x, "ex"])
        X = np.column_stack([np.ones(len(d)), d[x].values]); y = d["ex"].values
        beta = np.linalg.lstsq(X, y, rcond=None)[0]; e = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        sc = pd.DataFrame(X * e[:, None]).groupby(d["day"].values).sum().values
        G = len(sc); V = XtX @ (sc.T @ sc) @ XtX * G / (G - 1)
        return pd.Series({"n": len(d), "days": G, "slope": beta[1], "t": beta[1] / np.sqrt(V[1, 1])})

    def grp(d, g):
        def f(x):
            n = len(x); m = x.mean(); s = x.std()
            return pd.Series({"n": n, "mean_ex%": round(m, 3), "t": round(m / (s / np.sqrt(n)), 2) if n > 2 else np.nan})
        return d.groupby(g, observed=True)["ex"].apply(f).unstack()

    out = {}
    near = df["dist"] <= 5
    out["reg_lvrel_all"] = creg(df, "lvrel")
    out["reg_lvrel_near"] = creg(df[near], "lvrel")
    out["reg_v5_near"] = creg(df[near], "v5")
    out["reg_lvrel_by_half"] = pd.DataFrame({h: creg(df[(df.wn <= 15) == (h == "w5-w15")], "lvrel") for h in ["w5-w15", "w16-w18"]})
    out["reg_lvrel_near_by_half"] = pd.DataFrame({h: creg(df[near & ((df.wn <= 15) == (h == "w5-w15"))], "lvrel") for h in ["w5-w15", "w16-w18"]})
    out["reg_r1_all"] = creg(df, "r1")
    df["negr1"] = (-df["r1"]).clip(lower=0)
    out["reg_negr1"] = creg(df, "negr1")
    out["reg_rngrel"] = creg(df, "rngrel")
    out["reg_dist_near10"] = creg(df[df["dist"] <= 10], "dist")
    out["near_by_profile"] = grp(df[near], [df.loc[near, "trend"], df.loc[near, "agit"]])
    out["all_by_profile"] = grp(df, [df["trend"], df["agit"]])
    out["lvrel_by_profile"] = pd.DataFrame({f"{t}_{a}": creg(df[(df.trend == t) & (df.agit == a)], "lvrel")
                                             for t in ["rising", "choppy", "falling"] for a in ["calm", "agitated"]
                                             if ((df.trend == t) & (df.agit == a)).sum() > 40})
    out["near_r30_flat_by_half"] = grp(df[near & (df.r30 > -7)], np.where(df[near & (df.r30 > -7)].wn <= 15, "w5-w15", "w16-w18"))
    out["near_lowvol_by_half"] = grp(df[near & (df.lvrel < np.log(0.76))], np.where(df[near & (df.lvrel < np.log(0.76))].wn <= 15, "w5-w15", "w16-w18"))
    out["lvrel_quint_by_coin_sign"] = df.groupby("coin").apply(lambda d: creg(d, "lvrel")["t"]).round(2)
    out["wd_by_half"] = grp(df, [np.where(df.wn <= 15, "a", "b"), df["wd"]]).unstack(0)["mean_ex%"]
    return out

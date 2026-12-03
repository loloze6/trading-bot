import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; o = b["open"].values; l = b["low"].values
            n = len(b)
            ret1 = pd.Series(c).pct_change()
            vol20 = ret1.rolling(20, min_periods=10).std().values
            for t in range(n):
                r = {"coin": coin, "win": w, "pos": t, "year": pd.Timestamp(b["timestamp"].iat[t]).year,
                     "day": pd.Timestamp(b["timestamp"].iat[t]).floor("D"),
                     "trend": b["regime_trend"].iat[t], "agit": b["regime_agitation"].iat[t],
                     "drop": (o[t]-l[t])/o[t],
                     "rec": (c[t]-l[t])/(o[t]-l[t]) if o[t] > l[t] else np.nan,
                     "oc_v": (o[t]-c[t])/o[t]/vol20[t] if vol20[t] > 0 else np.nan,
                     "dayret_v": ret1.iat[t]/vol20[t] if vol20[t] > 0 else np.nan}
                for hz in (1, 2, 3):
                    r[f"f{hz}"] = c[t+hz]/c[t]-1 if t+hz < n else np.nan
                    r[f"g{hz}"] = (t % hz == 0)
                rows.append(r)
    df = pd.DataFrame(rows)
    for hz in (1, 2, 3):
        m = df[df[f"g{hz}"]].groupby("coin")[f"f{hz}"].mean()
        df[f"x{hz}"] = df[f"f{hz}"] - df["coin"].map(m)
    ca = df[(df.trend == "choppy") & (df.agit == "agitated")].copy()
    out = {}
    def clus(s, xcol, ycol):
        s = s.dropna(subset=[xcol, ycol])
        if len(s) < 10: return (np.nan, np.nan, len(s), 0)
        x = s[xcol].values; y = s[ycol].values
        X = np.column_stack([np.ones(len(x)), x]); beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        sc = pd.DataFrame(X * e[:, None]); sc["d"] = s["day"].values
        S = sc.groupby("d").sum().values
        A = np.linalg.inv(X.T @ X); V = A @ (S.T @ S) @ A
        return (beta[1], beta[1]/np.sqrt(V[1, 1]), len(s), s["day"].nunique())
    def meant(s, ycol):
        s = s.dropna(subset=[ycol])
        d = s.groupby("day")[ycol].sum()
        dev = s.groupby("day")[ycol].apply(lambda v: (v).sum())
        m = s[ycol].mean()
        res = s[ycol] - m
        se = np.sqrt((res.groupby(s["day"]).sum()**2).sum())/len(s)
        return (100*m, m/se if se > 0 else np.nan, len(s), s["day"].nunique())
    sharp = ca[ca["drop"] >= 0.05]
    tab = {}
    for hz in (1, 2, 3):
        g = sharp[sharp[f"g{hz}"]]
        tab[f"h{hz} slope x3 on rec"] = clus(g, "rec", f"x{hz}")
        tab[f"h{hz} slope on oc_v"] = clus(g, "oc_v", f"x{hz}")
        tab[f"h{hz} mean all sharp"] = meant(g, f"x{hz}")
        tab[f"h{hz} mean sharp rec<1/2"] = meant(g[g.rec < 0.5], f"x{hz}")
        tab[f"h{hz} mean sharp rec>=1/2"] = meant(g[g.rec >= 0.5], f"x{hz}")
        gca = ca[ca[f"g{hz}"]]
        tab[f"h{hz} allCA slope on -dayret_v"] = clus(gca.assign(nd=-gca.dayret_v), "nd", f"x{hz}")
    out["clustered (coef or mean%, t, n, days)"] = pd.DataFrame(tab, index=["coef_or_mean", "t", "n", "days"]).T.round(4)
    g = sharp[sharp.g1].copy()
    g["low_close"] = g.rec < 0.5
    out["h1 sharp by year x lowclose"] = g.groupby(["year", "low_close"])["x1"].agg(["count", "mean"]).round(4)
    out["h1 sharp by coin x lowclose"] = g.groupby(["coin", "low_close"])["x1"].agg(["count", "mean"]).round(4)
    gq = sharp[sharp.g1].copy()
    gq["ocq"] = pd.qcut(gq["oc_v"], 4, labels=False, duplicates="drop")
    out["h1 sharp by oc_v quartile"] = gq.groupby("ocq").agg(n=("x1", "count"), mean=("x1", "mean"), oc=("oc_v", "mean")).round(4)
    return out

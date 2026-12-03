import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            n = len(b)
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(n)
            for i in range(n):
                age[i] = (age[i-1] + 1 if i > 0 else 1) if fa[i] else 0
            fall = b["regime_trend"].eq("falling").values
            fage = np.zeros(n)
            for i in range(n):
                fage[i] = (fage[i-1] + 1 if i > 0 else 1) if fall[i] else 0
            agit = b["regime_agitation"].eq("agitated").values
            aage = np.zeros(n)
            for i in range(n):
                aage[i] = (aage[i-1] + 1 if i > 0 else 1) if agit[i] else 0
            # days since lowest close in window so far
            dsl = np.zeros(n); m = np.inf; li = 0
            for i in range(n):
                if c[i] <= m: m = c[i]; li = i
                dsl[i] = i - li
            hi = pd.Series(c).cummax().values
            dd = c / hi - 1
            starts_fa = fa[0]
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    if not fa[i]: continue
                    rows.append(dict(coin=coin, w=w, h=h, ret=c[i+h]/c[i]-1, age=age[i], fage=fage[i],
                                     aage=aage[i], fc=b["forecast"].iloc[i], dd=dd[i], dsl=dsl[i],
                                     startfa=starts_fa, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     day=str(pd.Timestamp(b["timestamp"].iloc[i]).date())))
    d = pd.DataFrame(rows)
    # coin's mean over all its windows from all grid bars
    allr = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].values.astype(float)
            for h in (1, 3, 5, 10):
                for i in range(0, len(c) - h, h):
                    allr.append(dict(coin=coin, h=h, ret=c[i+h]/c[i]-1))
    mu = pd.DataFrame(allr).groupby(["coin", "h"])["ret"].mean().rename("mu")
    d = d.join(mu, on=["coin", "h"]); d["ex"] = d["ret"] - d["mu"]
    out = {}
    def multi(g, xs):
        g = g.dropna(subset=xs + ["ex"])
        X = np.column_stack([np.ones(len(g))] + [(g[x] - g[x].mean()) / g[x].std() for x in xs])
        beta, *_ = np.linalg.lstsq(X, g["ex"].values, rcond=None)
        res = g["ex"].values - X @ beta
        s2 = res @ res / (len(g) - X.shape[1])
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        return pd.Series({**{f"t_{x}": b_/s for x, b_, s in zip(xs, beta[1:], se[1:])}, "n": len(g)})
    out["joint_age_fc_dd_dsl_by_h"] = d.groupby("h").apply(lambda g: multi(g, ["age", "fc", "dd", "dsl"]))
    out["single_t_fage_aage_dsl"] = d.groupby("h").apply(lambda g: pd.Series({
        "t_fage": multi(g, ["fage"])["t_fage"], "t_aage": multi(g, ["aage"])["t_aage"],
        "t_dsl": multi(g, ["dsl"])["t_dsl"], "corr_age_fc": g["age"].corr(g["fc"])}))
    def daytslope(g):
        g = g.copy(); x = g["age"] - g["age"].mean()
        b_ = (x * g["ex"]).sum() / (x**2).sum()
        res = g["ex"] - g["ex"].mean() - b_ * x
        sc = (x * res).groupby(g["day"]).sum()
        se = np.sqrt((sc**2).sum()) / (x**2).sum()
        return pd.Series(dict(slope=b_, t_daycluster=b_/se, days=g["day"].nunique(), n=len(g)))
    out["age_slope_dayclustered_by_h"] = d.groupby("h").apply(daytslope)
    out["h3_age_slope_by_coin"] = d[d.h == 3].groupby("coin").apply(lambda g: daytslope(g) if len(g) > 5 else None)
    out["h1_age_slope_by_window"] = d[d.h == 1].groupby("w").apply(lambda g: daytslope(g) if len(g) > 10 else None)
    d3 = d[d.h == 3].copy()
    d3["ageb"] = pd.cut(d3["age"], [0, 10, 20, 30, 45, 400]).astype(str)
    out["h3_by_age_bin"] = d3.groupby("ageb")["ex"].agg(["count", "mean", "median"])
    d1 = d[d.h == 1].copy()
    d1["ageb"] = pd.cut(d1["age"], [0, 10, 20, 30, 45, 400]).astype(str)
    out["h1_by_age_bin"] = d1.groupby("ageb")["ex"].agg(["count", "mean"])
    out["share_windows_starting_in_FA"] = d.groupby("h")["startfa"].mean()
    out["age_max"] = d["age"].max()
    return out

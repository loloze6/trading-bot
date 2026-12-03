def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    out = {}
    def build(offset):
        rows = []; allgrid = {}
        for coin, wins in data["bars"].items():
            g_all = []
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float)
                fwd = c.shift(-H) / c - 1
                g_all.append(fwd.iloc[np.arange(0, len(b), H)].dropna())
                r1 = c.pct_change()
                vol20 = r1.rolling(20).std()
                vol90 = r1.rolling(90).std()
                dsl = b["low"].rolling(20).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
                dsl10 = b["low"].rolling(10).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
                lo20 = b["low"].rolling(20).min()
                dist_lo = c / lo20 - 1
                ret10 = c / c.shift(10) - 1
                age = b.get("debug_info.components.below_ma_age.last_history_value")
                ts = pd.to_datetime(b["timestamp"])
                inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
                for i in np.arange(offset, len(b), H):
                    if i + H >= len(b) or not inreg.iloc[i]:
                        continue
                    rows.append(dict(coin=coin, win=w, day=ts.iloc[i].normalize(), fwd=fwd.iloc[i],
                                     age=(-age.iloc[i] if age is not None else np.nan),
                                     vol20=vol20.iloc[i], vr=vol20.iloc[i] / vol90.iloc[i],
                                     dsl=dsl.iloc[i], dsl10=dsl10.iloc[i], dist_lo=dist_lo.iloc[i],
                                     ret10=ret10.iloc[i]))
            allgrid[coin] = pd.concat(g_all)
        df = pd.DataFrame(rows)
        df["ex"] = df["fwd"] - df["coin"].map({k: v.mean() for k, v in allgrid.items()})
        return df
    def daytest(d, f):
        d = d[[f, "ex", "day", "win", "coin"]].dropna()
        x = d[f] - d[f].mean()
        sl = (x * d["ex"]).sum() / (x ** 2).sum()
        res = d["ex"] - d["ex"].mean() - sl * x
        s = (x * res).groupby(d["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (x ** 2).sum()
        return sl, sl / se, len(d), d["day"].nunique()
    res = []
    for off in range(5):
        df = build(off)
        for f in ["dsl", "dsl10", "vol20", "vr", "dist_lo", "ret10", "age"]:
            sl, t, n, nd = daytest(df, f)
            rho = stats.spearmanr(df[[f, "ex"]].dropna()[f], df[[f, "ex"]].dropna()["ex"])[0]
            res.append(dict(off=off, feat=f, n=n, days=nd, rho=round(rho, 3), t_day=round(t, 2)))
    out["day-clustered t by grid offset"] = pd.DataFrame(res).pivot(index="feat", columns="off", values="t_day")
    out["rho by grid offset"] = pd.DataFrame(res).pivot(index="feat", columns="off", values="rho")
    df = build(0)
    d = df.dropna(subset=["dsl", "vol20", "age"])
    X = np.column_stack([np.ones(len(d)), d["dsl"], d["vol20"], d["age"]])
    beta, *_ = np.linalg.lstsq(X, d["ex"], rcond=None)
    r = d["ex"] - X @ beta
    cov = np.linalg.inv(X.T @ X) * (r ** 2).sum() / (len(d) - 4)
    out["joint OLS dsl, vol20, age: coef, t"] = pd.DataFrame({"coef": beta, "t": beta / np.sqrt(np.diag(cov))},
                                                             index=["const", "dsl", "vol20", "age"])
    out["corr dsl,vol20,age"] = d[["dsl", "vol20", "age"]].corr().round(2)
    d["dslg"] = pd.cut(d["dsl"], [-1, 2, 6, 12, 20])
    out["ex by days since 20d low (%)"] = d.groupby("dslg")["ex"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 100)
    d["half"] = np.where(d["dsl"] <= d["dsl"].median(), "fresh", "old")
    out["fresh/old low by window (%)"] = d.groupby(["win", "half"])["ex"].mean().unstack() * 100
    out["fresh/old low by coin (%)"] = d.groupby(["coin", "half"])["ex"].mean().unstack() * 100
    return out

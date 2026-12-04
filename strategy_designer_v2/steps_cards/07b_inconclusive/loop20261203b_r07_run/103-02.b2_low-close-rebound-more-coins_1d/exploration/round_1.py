def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allret.append(c[1:] / c[:-1] - 1)
        mu = np.nanmean(np.concatenate(allret)) if allret else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            h = b["high"].astype(float).values; l = b["low"].astype(float).values
            n = len(b)
            r1 = np.full(n, np.nan); r1[1:] = c[1:] / c[:-1] - 1
            sd = pd.Series(r1).rolling(60, min_periods=20).std().shift(1).values
            for H in (1, 2, 3):
                pass
            f1 = np.full(n, np.nan); f1[:-1] = c[1:] / c[:-1] - 1
            f3 = np.full(n, np.nan); f3[:-3] = c[3:] / c[:-3] - 1
            rng = h - l
            loc = np.where(rng > 0, (h - c) / np.where(rng > 0, rng, 1), np.nan)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(n):
                if b["regime_trend"].iat[i] == "choppy" and b["regime_agitation"].iat[i] == "agitated" and r1[i] < 0:
                    rows.append(dict(coin=coin, w=w, year=ts.iat[i].year, day=ts.iat[i].normalize(),
                                     loc=loc[i], fc=b["forecast"].iat[i], z=r1[i] / sd[i] if sd[i] > 0 else np.nan,
                                     ex1=f1[i] - mu, ex3=f3[i] - 3 * mu, r1=r1[i]))
    d = pd.DataFrame(rows).dropna(subset=["ex1", "loc"])
    out = {}
    out["n cases, days"] = f"{len(d)} cases, {d['day'].nunique()} days"
    d["locq"] = pd.qcut(d["loc"], 5, labels=False)
    g = d.groupby("locq").agg(n=("ex1", "size"), loc=("loc", "mean"), ex1=("ex1", "mean"),
                              t1=("ex1", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))), ex3=("ex3", "mean"))
    out["by close-location quintile (4=at low)"] = g
    d2 = d.dropna(subset=["z"]).copy()
    d2["zq"] = pd.qcut(d2["z"], 5, labels=False)
    out["by scaled-fall quintile (0=deepest)"] = d2.groupby("zq").agg(n=("ex1", "size"), z=("z", "mean"),
        ex1=("ex1", "mean"), t1=("ex1", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))), ex3=("ex3", "mean"))
    d2["deep"] = d2["z"] < d2["z"].quantile(0.4)
    d2["low"] = d2["loc"] > 0.7
    out["deep x lowclose"] = d2.groupby(["deep", "low"])["ex1"].agg(["size", "mean"])
    def slope(df, x, y="ex1"):
        df = df.dropna(subset=[x, y])
        if len(df) < 10: return np.nan, np.nan, len(df)
        s = stats.linregress(df[x], df[y]); return s.slope, s.slope / s.stderr, len(df)
    rc = {}
    for coin, gg in d.groupby("coin"):
        a = slope(gg, "loc"); b2 = slope(gg.dropna(subset=["z"]), "z")
        rc[coin] = dict(n=a[2], mean_ex1=gg["ex1"].mean(), slope_loc=a[0], t_loc=a[1], slope_z=b2[0], t_z=b2[1])
    out["by coin"] = pd.DataFrame(rc).T
    ry = {}
    for y, gg in d.groupby("year"):
        a = slope(gg, "loc"); b2 = slope(gg.dropna(subset=["z"]), "z")
        ry[y] = dict(n=a[2], mean_ex1=gg["ex1"].mean(), t_loc=a[1], t_z=b2[1])
    out["by year"] = pd.DataFrame(ry).T
    a = slope(d, "loc"); out["pooled loc slope ex1"] = f"{a[0]:.4f} t {a[1]:.2f} n {a[2]}"
    a = slope(d, "loc", "ex3"); out["pooled loc slope ex3"] = f"{a[0]:.4f} t {a[1]:.2f}"
    a = slope(d2, "z"); out["pooled z slope ex1"] = f"{a[0]:.4f} t {a[1]:.2f} n {a[2]}"
    a = slope(d2, "z", "ex3"); out["pooled z slope ex3"] = f"{a[0]:.4f} t {a[1]:.2f}"
    d2["r1q"] = pd.qcut(d2["r1"], 5, labels=False)
    out["by raw fall quintile"] = d2.groupby("r1q")["ex1"].agg(["size", "mean"])
    out["mean ex1 all cases t"] = f"{d['ex1'].mean():.4f} t {d['ex1'].mean()/(d['ex1'].std()/np.sqrt(len(d))):.2f}"
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allret = {1: [], 2: [], 3: []}
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].values; o = b["open"].values; h = b["high"].values; l = b["low"].values
            n = len(b)
            rng = pd.Series(h - l)
            mrng = rng.rolling(20, min_periods=10).mean().shift(1).values
            r1 = pd.Series(c).pct_change().values
            sd = pd.Series(r1).rolling(20, min_periods=10).std().shift(1).values
            ts = pd.to_datetime(b["timestamp"])
            for H in allret:
                for i in range(0, n - H, H):
                    allret[H].append(c[i + H] / c[i] - 1)
            for i in range(n):
                f = {}
                for H in (1, 2, 3):
                    f["f%d" % H] = c[i + H] / c[i] - 1 if (i + H < n and i % H == 0) else np.nan
                rows.append(dict(coin=coin, w=w, day=ts.iat[i].normalize(), yr=ts.iat[i].year,
                                 fa=(b["regime_trend"].iat[i] == "falling") and (b["regime_agitation"].iat[i] == "agitated"),
                                 trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                                 lowsh=(min(o[i], c[i]) - l[i]) / mrng[i],
                                 clv=(c[i] - l[i]) / (h[i] - l[i]) if h[i] > l[i] else np.nan,
                                 drop=(o[i] - l[i]) / mrng[i],
                                 r1s=r1[i] / sd[i], **f))
        drift[coin] = {H: np.mean(v) for H, v in allret.items()}
    df = pd.DataFrame(rows)
    for H in (1, 2, 3):
        df["x%d" % H] = df["f%d" % H] - df["coin"].map(lambda k: drift[k][H])
    df["neg_r1s"] = -df["r1s"]; df["low_close"] = 1 - df["clv"]
    out = {}
    def slope_day(d, ft, y):
        d = d[[ft, y, "day"]].dropna()
        if len(d) < 30: return None
        X = d[ft] - d[ft].mean()
        b_ = (X * d[y]).sum() / (X ** 2).sum()
        e = d[y] - d[y].mean() - b_ * X
        s = (X * e).groupby(d["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (X ** 2).sum()
        return len(d), d["day"].nunique(), b_ / se
    res = []
    for (t, a), g in df.groupby(["trend", "agit"]):
        for ft in ["neg_r1s", "low_close", "lowsh", "drop"]:
            for H in (1, 2, 3):
                r = slope_day(g, ft, "x%d" % H)
                if r: res.append(dict(reg=t + "_" + a, feat=ft, H=H, n=r[0], days=r[1], t_day=round(r[2], 2)))
    R = pd.DataFrame(res)
    out["fa slopes (clustered by day)"] = R[R.reg == "falling_agitated"].set_index(["feat", "H"])
    out["H1 t by regime"] = R[R.H == 1].pivot(index="reg", columns="feat", values="t_day")
    fa = df[df.fa]
    for ft in ["neg_r1s", "low_close"]:
        d = fa[[ft, "x1"]].dropna().copy()
        d["q"] = pd.qcut(d[ft].rank(method="first"), 5, labels=False)
        out["fa x1 %% by quintile of %s" % ft] = d.groupby("q")["x1"].agg(["count", "mean"]).assign(mean=lambda z: z["mean"] * 100).round(3)
    yr = []
    for (c_, y_), g in fa.groupby(["coin", "yr"]):
        r = slope_day(g, "neg_r1s", "x1")
        if r: yr.append(dict(coin=c_, yr=y_, n=r[0], t=round(r[2], 2)))
    out["fa neg_r1s H1 by coin-year"] = pd.DataFrame(yr)
    by = []
    for y_, g in fa.groupby("yr"):
        r = slope_day(g, "neg_r1s", "x1")
        if r: by.append(dict(yr=y_, n=r[0], t=round(r[2], 2)))
    out["fa neg_r1s H1 by year"] = pd.DataFrame(by)
    by = []
    for c_, g in fa.groupby("coin"):
        r = slope_day(g, "neg_r1s", "x1")
        r2 = slope_day(g, "low_close", "x1")
        if r: by.append(dict(coin=c_, n=r[0], t_negr1s=round(r[2], 2), t_lowclose=round(r2[2], 2) if r2 else np.nan))
    out["fa H1 by coin"] = pd.DataFrame(by)
    return out

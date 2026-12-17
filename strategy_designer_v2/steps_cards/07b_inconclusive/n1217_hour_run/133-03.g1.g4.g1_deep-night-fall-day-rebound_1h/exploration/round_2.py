def explore(data):
    import numpy as np, pandas as pd
    H = [12, 24, 48]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            ts = pd.to_datetime(b["timestamp"])
            close_t = ts + pd.Timedelta(hours=1)
            r4 = c / c.shift(4) - 1
            sc = r4.abs().rolling(720, min_periods=200).mean()
            z = r4 / sc
            d = pd.DataFrame({"coin": coin, "win": w, "hour": close_t.dt.hour,
                              "day": close_t.dt.floor("D"), "z": z,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "year": close_t.dt.year})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1 - drift[(coin, h)]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D[D["z"] < 0].dropna(subset=["z", "f24"])
    D["fall"] = -D["z"]

    def cl(sub, y="f24"):
        sub = sub.dropna(subset=[y])
        if len(sub) < 30:
            return pd.Series({"n": len(sub)})
        x = sub["fall"].values; yy = sub[y].values
        X = np.column_stack([np.ones(len(x)), x])
        XtX = np.linalg.inv(X.T @ X); beta = XtX @ X.T @ yy
        e = yy - X @ beta
        g = pd.DataFrame({"d": sub["day"].values, "a": e, "b": e * x}).groupby("d")[["a", "b"]].sum().values
        V = XtX @ (g.T @ g) @ XtX
        dd = pd.DataFrame({"d": sub["day"].values, "r": yy - yy.mean()}).groupby("d")["r"].sum()
        mt = yy.mean() / (np.sqrt((dd**2).sum()) / len(yy))
        return pd.Series({"n": len(sub), "days": sub["day"].nunique(), "mean_bps": yy.mean()*1e4, "mean_t": mt,
                          "slope_bps": beta[1]*1e4, "slope_t": beta[1]/np.sqrt(V[1, 1])})

    def pick(hours):
        return D[D["hour"].isin(hours)].sort_values("fall", ascending=False).drop_duplicates(["coin", "day"])
    N = pick([1, 2]); B = pick([13, 14])  # quiet vs busy pair of closes
    out = {}
    out["night vs busy by agit h24"] = pd.concat({"night": N.groupby("agit").apply(cl), "busy": B.groupby("agit").apply(cl)}).round(3)
    NA = N[N["agit"] == "agitated"]
    out["night agitated by year"] = NA.groupby("year").apply(cl).round(3)
    out["night agitated by coin"] = NA.groupby("coin").apply(cl).round(3)
    out["night agitated by horizon"] = pd.DataFrame({f"h{h}": cl(NA, f"f{h}") for h in H}).T.round(3)
    NA = NA.copy(); NA["q"] = pd.qcut(NA["fall"], 4, labels=False)
    out["night agitated fall quartile"] = NA.groupby("q").apply(lambda s: pd.Series({"n": len(s), "fall": s["fall"].mean(), "f24_bps": s["f24"].mean()*1e4})).round(2)
    N2 = N.copy(); N2["q"] = pd.qcut(N2["fall"], 5, labels=False)
    out["night fall quintile by agit f24 bps"] = N2.pivot_table(index="q", columns="agit", values="f24", aggfunc="mean").mul(1e4).round(1)
    out["night trend x agit"] = N.groupby(["trend", "agit"]).apply(cl).round(3)
    return out

def explore(data):
    import numpy as np, pandas as pd
    H = [6, 12, 24, 48]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        # drift per horizon: non-overlapping grid over all windows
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
        dm = sub.groupby("day")[y].sum()
        nd = len(dm)
        mt = yy.mean() / (np.sqrt((( dm - dm*0 - yy.mean()*sub.groupby("day").size())**2).sum())/len(yy)) if nd > 1 else np.nan
        return pd.Series({"n": len(sub), "days": nd, "mean_bps": yy.mean()*1e4, "mean_t": mt,
                          "slope_bps": beta[1]*1e4, "slope_t": beta[1]/np.sqrt(V[1, 1])})

    # night cases: one per coin-day, largest fall among close hours 1,2
    N = D[D["hour"].isin([1, 2])].sort_values("fall", ascending=False).drop_duplicates(["coin", "day"])
    out = {}
    out["night by horizon"] = pd.DataFrame({f"h{h}": cl(N, f"f{h}") for h in H}).T
    # all hours: same measure per close hour (one case per coin-day per hour)
    out["by close hour h24"] = pd.DataFrame({hr: cl(D[D["hour"] == hr]) for hr in range(24)}).T
    out["night by coin"] = N.groupby("coin").apply(cl).round(3)
    out["night by window"] = N.groupby("win").apply(cl).round(3)
    out["night by trend"] = N.groupby("trend").apply(cl).round(3)
    out["night by agit"] = N.groupby("agit").apply(cl).round(3)
    N["q"] = pd.qcut(N["fall"], 5, labels=False)
    out["night by fall quintile"] = N.groupby("q").apply(lambda s: pd.Series({"n": len(s), "fall_mean": s["fall"].mean(), "f24_bps": s["f24"].mean()*1e4, "f12_bps": s["f12"].mean()*1e4, "f48_bps": s["f48"].mean()*1e4})).round(2)
    return out

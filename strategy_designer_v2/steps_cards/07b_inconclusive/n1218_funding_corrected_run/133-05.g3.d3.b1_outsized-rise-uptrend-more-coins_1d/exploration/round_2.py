def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [3, 5, 10]
    rows = []
    for coin, wins in bars.items():
        allr = {h: [] for h in H}
        for w, df in wins.items():
            c = df["close"].values
            for h in H:
                for i in range(0, len(c) - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift = {h: np.mean(allr[h]) for h in H}
        usual = {h: np.std(allr[h], ddof=1) for h in H}
        for w, df in wins.items():
            c = df["close"].values
            f = df["forecast"].values
            ts = pd.to_datetime(df["timestamp"])
            n = len(c)
            for h in H:
                for i in range(0, n, h):
                    if not (f[i] > 0) or i + h >= n:
                        continue
                    rows.append({"coin": coin, "win": w, "h": h, "f": f[i],
                                 "day": ts.iloc[i].normalize(),
                                 "agit": df["regime_agitation"].iloc[i],
                                 "trend": df["regime_trend"].iloc[i],
                                 "x": c[i + h] / c[i] - 1 - drift[h],
                                 "s": (c[i + h] / c[i] - 1 - drift[h]) / usual[h]})
    d = pd.DataFrame(rows)

    def stats(g):
        ds = g.groupby("day")["x"].sum()
        D = len(ds)
        n = len(g)
        m = g["x"].mean()
        dev = (g["x"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / n
        wm = (g["x"] * g["f"]).sum() / g["f"].sum()
        wdev = (g["f"] * (g["x"] - wm)).groupby(g["day"]).sum()
        wse = np.sqrt((wdev ** 2).sum() * D / max(D - 1, 1)) / g["f"].sum()
        return pd.Series({"n": n, "days": D, "mean": m, "t_day": m / se if se > 0 else np.nan,
                          "wmean": wm, "wt_day": wm / wse if wse > 0 else np.nan,
                          "strength": g["s"].mean(), "share_pos": (g["x"] > 0).mean()})

    out = {}
    out["agit_by_h"] = d.groupby(["h", "agit"]).apply(stats)
    a = d[(d.agit == "agitated") & (d.h == 5)].copy()
    out["agitated_h5_by_window"] = a.groupby("win").apply(lambda g: pd.Series({"n": len(g), "mean": g["x"].mean()}))
    out["agitated_h5_by_coin"] = a.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "mean": g["x"].mean()}))
    a["terc"] = pd.qcut(a["f"].rank(method="first"), 3, labels=["low", "mid", "high"])
    out["agitated_h5_by_tercile"] = a.groupby("terc").apply(stats)
    na = d[(d.agit != "agitated") & (d.h == 5)].copy()
    na["terc"] = pd.qcut(na["f"].rank(method="first"), 3, labels=["low", "mid", "high"])
    out["not_agitated_h5_by_tercile"] = na.groupby("terc").apply(stats)
    out["agitated_windows_positive_share"] = float((out["agitated_h5_by_window"]["mean"] > 0).mean())
    return out

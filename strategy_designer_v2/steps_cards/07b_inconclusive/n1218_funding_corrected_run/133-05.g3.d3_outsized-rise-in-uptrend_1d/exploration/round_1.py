def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10, 20]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            ret1 = pd.Series(c).pct_change().values
            for i in range(0, n, 5):
                r = {"coin": coin, "win": w, "year": ts.iloc[i].year, "day": ts.iloc[i].normalize(),
                     "regime": b["regime"].iloc[i], "trend": b["regime_trend"].iloc[i],
                     "agit": b["regime_agitation"].iloc[i], "fc": b["forecast"].iloc[i], "r1": ret1[i]}
                for h in H:
                    r[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    for h in H:
        df[f"x{h}"] = df[f"f{h}"] - df.groupby("coin")[f"f{h}"].transform("mean")
    act = df[df["regime"] == "trending"].copy()
    act["fc"] = act["fc"].fillna(0)

    def slope(g, y="x5"):
        g = g.dropna(subset=[y])
        if len(g) < 20 or g["fc"].std() == 0:
            return pd.Series({"n": len(g), "slope": np.nan, "t": np.nan})
        x = g["fc"].values; yy = g[y].values
        xm = x - x.mean(); bta = (xm * (yy - yy.mean())).sum() / (xm ** 2).sum()
        e = yy - yy.mean() - bta * xm
        s = pd.DataFrame({"d": g["day"].values, "v": xm * e}).groupby("d")["v"].sum()
        se = np.sqrt((s ** 2).sum()) / (xm ** 2).sum()
        return pd.Series({"n": len(g), "slope": bta, "t": bta / se})

    out = {}
    out["all_by_horizon"] = pd.DataFrame({h: slope(act, f"x{h}") for h in H}).T
    out["by_coin"] = act.groupby("coin").apply(slope)
    out["by_window"] = act.groupby("win").apply(slope)
    out["by_trend"] = act.groupby("trend").apply(slope)
    out["by_agit"] = act.groupby("agit").apply(slope)
    act["fcbin"] = pd.cut(act["fc"], [-0.01, 0, 5, 10, 15, 20.1])
    out["by_fc_bin"] = act.groupby("fcbin")[["x1", "x5", "x10", "x20"]].agg(["mean", "count"])
    # positive-forecast cases vs zero-forecast cases inside regime
    pos = act[act.fc > 0]["x5"].dropna(); zer = act[act.fc == 0]["x5"].dropna()
    out["pos_minus_zero_x5"] = pd.Series({"pos_mean": pos.mean(), "zero_mean": zer.mean(),
                                          "t_welch": stats.ttest_ind(pos, zer, equal_var=False).statistic,
                                          "npos": len(pos), "nzero": len(zer)})
    # outside regime: up days when 20d return <= 0
    out["outside_regime_mean_x5"] = df[df["regime"] != "trending"]["x5"].agg(["mean", "count"])
    return out

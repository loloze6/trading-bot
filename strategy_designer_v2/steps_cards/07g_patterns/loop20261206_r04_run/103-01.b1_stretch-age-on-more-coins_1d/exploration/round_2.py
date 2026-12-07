def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(b) - H, H):
                allr.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(allr)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            comp = b["debug_info.components"]
            def raw(x):
                try:
                    if isinstance(x, str):
                        import json
                        x = json.loads(x.replace("'", '"').replace("nan", "null").replace("None", "null"))
                    return x["stretch_age"]["last_history_value"]
                except Exception:
                    return np.nan
            sa = comp.apply(raw)
            r1 = c.pct_change()
            dd60 = c / c.rolling(60, min_periods=20).max() - 1
            ma200gap = np.nan
            for i in range(0, len(b) - H, H):
                if not fa.iloc[i]:
                    continue
                fwd = c.iloc[i + H] / c.iloc[i] - 1
                rows.append(dict(coin=coin, win=w, day=str(b["timestamp"].iloc[i])[:10], ex=fwd - drift[coin],
                                 sa=sa.iloc[i], r1=r1.iloc[i], dd60=dd60.iloc[i],
                                 fc=b["forecast"].iloc[i], al=b["postRebalance_current_allocation"].iloc[i]))
    df = pd.DataFrame(rows)
    out = {}
    out["raw stretch_age coverage"] = pd.Series({"n": len(df), "non-missing sa": df["sa"].notna().sum()})
    d = df.dropna(subset=["sa"])
    if len(d) >= 20:
        d = d.copy()
        d["bin"] = pd.qcut(d["sa"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
        out["ex by raw age quartile"] = d.groupby("bin")["ex"].agg(["count", "mean", "std"])
        out["sa range by quartile"] = d.groupby("bin")["sa"].agg(["min", "max"])
        rho, p = stats.spearmanr(d["sa"], d["ex"])
        out["spearman raw age"] = pd.Series({"rho": rho, "p": p, "n": len(d)})
        # day-clustered regression of ex on age
        g = d.groupby("day").agg(ex=("ex", "mean"), sa=("sa", "mean"))
        sl = stats.linregress(g["sa"], g["ex"])
        out["day-clustered slope"] = pd.Series({"slope": sl.slope, "t": sl.slope / sl.stderr, "days": len(g)})
        # per-coin direction
        out["older-younger by coin"] = d.groupby("coin").apply(
            lambda x: pd.Series({"n": len(x), "old_minus_young": x[x.sa > x.sa.median()]["ex"].mean() - x[x.sa <= x.sa.median()]["ex"].mean()}))
        # depth partial: within age halves, depth terciles
        d["old"] = d["sa"] > d["sa"].median()
        d["deep"] = d["dd60"] < d["dd60"].median()
        out["ex by age half x depth half"] = d.groupby(["old", "deep"])["ex"].agg(["count", "mean"])
    # book: largest gain/loss days context
    bd = []
    for coin, wins in data["days"].items():
        for w, dy in wins.items():
            dy = dy.copy(); dy["coin"] = coin
            bd.append(dy)
    bd = pd.concat(bd).dropna(subset=["book_return"])
    bd = bd[bd["book_return"] != 0]
    out["book nonzero days"] = pd.Series({"n": len(bd), "mean": bd["book_return"].mean(),
                                          "top5pct share of sum": bd["book_return"].nlargest(max(1, len(bd)//20)).sum() / bd["book_return"].sum()})
    out["book ret by coin"] = bd.groupby("coin")["book_return"].agg(["count", "mean", "sum"])
    return out

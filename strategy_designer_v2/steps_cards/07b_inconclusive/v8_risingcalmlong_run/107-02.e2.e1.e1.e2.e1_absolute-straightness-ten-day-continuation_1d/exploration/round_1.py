def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    # coin mean returns per horizon on grid, over all windows
    rows = []
    means = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            means[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            c = df["close"].values
            f = df["forecast"].fillna(0).values
            ts = pd.to_datetime(df["timestamp"])
            n = len(c)
            for i in range(0, n, 10):
                if f[i] <= 0:
                    continue
                r10p = c[i] / c[i - 10] - 1 if i >= 10 else np.nan
                if i >= 10:
                    d = np.abs(np.diff(c[i - 10:i + 1]))
                    er = abs(c[i] - c[i - 10]) / d.sum() if d.sum() > 0 else np.nan
                    upshare = (np.diff(c[i - 10:i + 1]) > 0).mean()
                else:
                    er = np.nan; upshare = np.nan
                row = dict(coin=coin, win=w, year=ts.iloc[i].year, f=f[i], r10p=r10p, er=er, up=upshare)
                for h in H:
                    row[f"x{h}"] = (c[i + h] / c[i] - 1 - means[(coin, h)]) if i + h < n else np.nan
                rows.append(row)
    d = pd.DataFrame(rows)
    out = {}
    def slope(df, x, y):
        df = df[[x, y]].dropna()
        if len(df) < 5:
            return pd.Series({"n": len(df)})
        r = stats.linregress(df[x], df[y])
        return pd.Series({"n": len(df), "slope": r.slope, "t": r.slope / r.stderr, "meanx": df[y].mean()})
    out["by_horizon_forecast"] = pd.DataFrame({h: slope(d, "f", f"x{h}") for h in H}).T
    out["by_horizon_er"] = pd.DataFrame({h: slope(d, "er", f"x{h}") for h in H}).T
    out["by_horizon_upshare"] = pd.DataFrame({h: slope(d, "up", f"x{h}") for h in H}).T
    out["by_horizon_r10p"] = pd.DataFrame({h: slope(d, "r10p", f"x{h}") for h in H}).T
    d["fq"] = pd.qcut(d["f"].rank(method="first"), 3, labels=["low", "mid", "high"])
    out["tercile_x10"] = d.groupby("fq")[["x5", "x10", "x20"]].agg(["mean", "count"])
    out["by_coin"] = d.groupby("coin").apply(lambda g: slope(g, "f", "x10"))
    out["by_year"] = d.groupby("year").apply(lambda g: slope(g, "f", "x10"))
    # multiple regression x10 on er and r10p
    dd = d[["er", "r10p", "x10", "up"]].dropna()
    X = np.column_stack([np.ones(len(dd)), dd["er"], dd["r10p"]])
    b, res, *_ = np.linalg.lstsq(X, dd["x10"].values, rcond=None)
    resid = dd["x10"].values - X @ b
    s2 = resid @ resid / (len(dd) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["multi_er_r10p_x10"] = pd.DataFrame({"b": b, "t": b / se}, index=["const", "er", "r10p"])
    out["corr_er_r10p"] = float(dd["er"].corr(dd["r10p"]))
    out["corr_f_er"] = float(d[["f", "er"]].dropna().corr().iloc[0, 1])
    return out

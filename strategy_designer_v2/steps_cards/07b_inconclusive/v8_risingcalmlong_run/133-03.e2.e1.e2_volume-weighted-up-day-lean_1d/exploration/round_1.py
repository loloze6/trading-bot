def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hmeans = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (5, 10, 20)}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(c)
            for h in (5, 10, 20):
                idx = np.arange(0, n - h, h)
                allr[h] += list(c[idx + h] / c[idx] - 1)
        hmeans[coin] = {h: np.mean(v) if len(v) else np.nan for h, v in allr.items()}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            v = df["volume"].values
            r = pd.Series(c).pct_change()
            vw = (r * pd.Series(v)).rolling(10).sum() / pd.Series(v).rolling(10).sum()
            lean = (vw - r.rolling(10).mean()).values
            n = len(c)
            idx = np.arange(0, n - 10, 10)
            for i in idx:
                if df["regime_trend"].iat[i] != "rising" or df["regime_agitation"].iat[i] != "calm":
                    continue
                f10 = c[i + 10] / c[i] - 1
                f5 = c[i + 5] / c[i] - 1
                f20 = c[i + 20] / c[i] - 1 if i + 20 < n else np.nan
                r10p = c[i] / c[i - 10] - 1 if i >= 10 else np.nan
                rows.append(dict(coin=coin, win=w, year=pd.Timestamp(df["timestamp"].iat[i]).year,
                                 fc=df["forecast"].iat[i], lean=lean[i], past10=r10p,
                                 x5=f5 - hmeans[coin][5], x10=f10 - hmeans[coin][10],
                                 x20=f20 - hmeans[coin][20] if not np.isnan(f20) else np.nan))
    d = pd.DataFrame(rows)
    out = {}
    out["n"] = len(d)
    d["fpos"] = d["fc"] > 0
    out["by_fpos"] = d.groupby("fpos")[["x5", "x10", "x20"]].agg(["mean", "count"])
    d["leanq"] = pd.qcut(d["lean"], 5, labels=False, duplicates="drop")
    out["by_lean_quintile"] = d.groupby("leanq").agg(lean=("lean", "mean"), x5=("x5", "mean"), x10=("x10", "mean"),
                                                    x20=("x20", "mean"), n=("x10", "count"))
    out["by_coin"] = d.groupby("coin").agg(n=("x10", "count"), x10=("x10", "mean"),
                                          corr=("x10", lambda s: s.corr(d.loc[s.index, "lean"])))
    out["by_year"] = d.groupby("year").agg(n=("x10", "count"), x10=("x10", "mean"),
                                          corr=("x10", lambda s: s.corr(d.loc[s.index, "lean"])))
    def slope_t(y, x):
        m = (~np.isnan(y)) & (~np.isnan(x))
        if m.sum() < 10: return (np.nan, np.nan, m.sum())
        r = stats.linregress(x[m], y[m])
        return (r.slope, r.slope / r.stderr, m.sum())
    res = {}
    for h in ("x5", "x10", "x20"):
        res[h + "_fc"] = slope_t(d[h].values, d["fc"].values.astype(float))
        res[h + "_lean"] = slope_t(d[h].values, d["lean"].values)
    out["slopes"] = pd.DataFrame(res, index=["slope", "t", "n"]).T
    # lean adds beyond past10?
    m = d[["x10", "lean", "past10"]].dropna()
    X = np.column_stack([np.ones(len(m)), m["lean"], m["past10"]])
    b, *_ = np.linalg.lstsq(X, m["x10"], rcond=None)
    e = m["x10"] - X @ b
    s2 = (e @ e) / (len(m) - 3)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["multi_lean_past10"] = pd.DataFrame({"b": b, "t": b / se}, index=["const", "lean", "past10"])
    out["corr_lean_past10"] = float(m["lean"].corr(m["past10"]))
    return out

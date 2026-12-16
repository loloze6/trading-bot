def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allret = {}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            vol = b["volume"].values
            raw = b.get("debug_info.components.updown_vol.last_history_value")
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    allret.setdefault(h, []).append(c[i+h]/c[i]-1)
            # recompute raw lean from prices for every bar
            up = np.r_[np.nan, np.diff(c)] > 0
            dn = np.r_[np.nan, np.diff(c)] < 0
            s = pd.Series(vol)
            upv = (s.where(up)).rolling(20, min_periods=1).mean()
            dnv = (s.where(dn)).rolling(20, min_periods=1).mean()
            lean = np.log(upv/dnv).values
            lean[:20] = np.nan
            for i in range(0, n - 3, 3):
                r = {"coin": coin, "w": w, "i": i,
                     "rc": b["regime_trend"].iat[i] == "rising" and b["regime_agitation"].iat[i] == "calm",
                     "fc": b["forecast"].iat[i], "lean": lean[i],
                     "ret20": c[i]/c[i-20]-1 if i >= 20 else np.nan,
                     "year": pd.Timestamp(b["timestamp"].iat[i]).year}
                for h in (1, 3, 5, 10):
                    r[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(r)
        for h, v in allret.items():
            for r in rows:
                if r["coin"] == coin:
                    r[f"m{h}"] = np.mean(v)
    d = pd.DataFrame(rows)
    for h in (1, 3, 5, 10):
        d[f"x{h}"] = d[f"f{h}"] - d[f"m{h}"]
    rc = d[d.rc].copy()
    out = {}
    def slope(df, x, y):
        df = df[[x, y]].dropna()
        if len(df) < 10: return (np.nan, np.nan, len(df))
        r = stats.linregress(df[x], df[y])
        return (round(r.slope*1e4, 2), round(r.slope/r.stderr, 2), len(df))
    out["rc counts"] = len(rc)
    out["slope fc by horizon (bps per unit, t, n)"] = pd.DataFrame({h: slope(rc, "fc", f"x{h}") for h in (1, 3, 5, 10)}, index=["slope", "t", "n"])
    out["slope raw lean by horizon"] = pd.DataFrame({h: slope(rc, "lean", f"x{h}") for h in (1, 3, 5, 10)}, index=["slope", "t", "n"])
    out["slope fc per coin x3"] = pd.DataFrame({c: slope(g, "fc", "x3") for c, g in rc.groupby("coin")}, index=["slope", "t", "n"]).T
    out["slope fc per year x3"] = pd.DataFrame({c: slope(g, "fc", "x3") for c, g in rc.groupby("year")}, index=["slope", "t", "n"]).T
    rc["lq"] = pd.qcut(rc["lean"], 5, labels=False, duplicates="drop")
    out["x3 by raw lean quintile"] = rc.groupby("lq").agg(n=("x3", "count"), mean_x3=("x3", "mean"), mean_x5=("x5", "mean"), mean_x10=("x10", "mean"), lean=("lean", "mean"))
    rc["fpos"] = rc["fc"] > 0
    g = rc.groupby("fpos")["x3"]
    out["x3 forecast>0 vs 0"] = g.agg(["count", "mean", "std"])
    a = rc.loc[rc.fpos, "x3"].dropna(); bb = rc.loc[~rc.fpos, "x3"].dropna()
    out["welch fpos-f0 x3 t"] = float(stats.ttest_ind(a, bb, equal_var=False).statistic)
    pos = rc[rc.fpos]
    pos["fq"] = pd.qcut(pos["fc"], 3, labels=False, duplicates="drop")
    out["x3 by forecast tercile (fc>0)"] = pos.groupby("fq").agg(n=("x3", "count"), m=("x3", "mean"), fc=("fc", "mean"))
    rc["r20q"] = pd.qcut(rc["ret20"], 3, labels=False, duplicates="drop")
    out["slope fc by 20d-return tercile"] = pd.DataFrame({c: slope(g, "fc", "x3") for c, g in rc.groupby("r20q")}, index=["slope", "t", "n"]).T
    out["all-regime slope fc x3"] = str(slope(d, "lean", "x3"))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    # coin mean daily return over all windows, and horizon means
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            n = len(c)
            reg = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            ret1 = pd.Series(c).pct_change().values
            s = pd.Series(ret1)
            vol30 = s.rolling(30).std().values
            r3 = pd.Series(c).pct_change(3).values
            push = r3 / vol30
            for t in range(n):
                rec = {"coin": coin, "w": w, "t": t, "reg": bool(reg.iloc[t]),
                       "fc": float(df["forecast"].iloc[t]) if pd.notna(df["forecast"].iloc[t]) else np.nan,
                       "push": push[t], "ts": df["timestamp"].iloc[t]}
                for h in (1, 2, 3, 5):
                    rec[f"f{h}"] = c[t + h] / c[t] - 1 if t + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    out = {}
    drift = {}
    for h in (1, 2, 3, 5):
        g = d[d["t"] % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in (1, 2, 3, 5):
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(drift[h])
    cases = d[d["reg"] & (d["fc"] > 0)].copy()
    def tstat(sub, col, wcol=None):
        sub = sub.dropna(subset=[col])
        if wcol is None:
            m = sub[col].mean()
            dev = (sub[col] - m)
            byday = dev.groupby(sub["day"]).sum()
            se = np.sqrt((byday ** 2).sum()) / len(sub)
        else:
            W = sub[wcol].sum(); m = (sub[col] * sub[wcol]).sum() / W
            dev = sub[wcol] * (sub[col] - m)
            byday = dev.groupby(sub["day"]).sum()
            se = np.sqrt((byday ** 2).sum()) / W
        return m, m / se if se > 0 else np.nan, len(sub), sub["day"].nunique()
    hz = []
    for h in (1, 2, 3, 5):
        sub = cases[cases["t"] % h == 0]
        m, t, n, nd = tstat(sub, f"x{h}", "fc")
        mu, tu, _, _ = tstat(sub, f"x{h}")
        hz.append({"h": h, "wmean": m, "t_w": t, "mean_unw": mu, "t_unw": tu, "n": n, "days": nd})
    out["by horizon (fc>0, regime)"] = pd.DataFrame(hz)
    bc = []
    for coin, sub in cases.groupby("coin"):
        m, t, n, nd = tstat(sub, "x1", "fc")
        bc.append({"coin": coin, "wmean": m, "t": t, "n": n})
    out["by coin h1"] = pd.DataFrame(bc)
    by = []
    for y, sub in cases.groupby("year"):
        m, t, n, nd = tstat(sub, "x1", "fc")
        by.append({"year": y, "wmean": m, "t": t, "n": n})
    out["by year h1"] = pd.DataFrame(by)
    cases["q"] = pd.qcut(cases["fc"], 5, labels=False, duplicates="drop")
    out["by fc quintile"] = cases.groupby("q").agg(fc=("fc", "mean"), x1=("x1", "mean"), x3=("x3", "mean"), n=("x1", "size"))
    reg = d[d["reg"]].dropna(subset=["push"]).copy()
    reg["pq"] = pd.qcut(reg["push"], 6, labels=False)
    out["regime all bars by raw push sextile"] = reg.groupby("pq").agg(push=("push", "mean"), x1=("x1", "mean"), x2=("x2", "mean"), x3=("x3", "mean"), n=("x1", "size"))
    out["regime fc==0 vs >0 x1"] = reg.assign(pos=reg["fc"] > 0).groupby("pos")[["x1", "x3"]].agg(["mean", "count"])
    return out

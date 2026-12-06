def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    # drift per coin per horizon over all windows, non-overlapping
    H = [1, 2, 3, 5, 10, 20]
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; hi = df["high"]; lo = df["low"]
            hh = c.rolling(30, min_periods=30).max()
            rng = (hi - lo).rolling(30, min_periods=30).mean()
            dep_re = (hh - c) / rng
            dep = df.get("debug_info.components.depth_below_high.last_history_value")
            dep = dep.where(dep.notna(), dep_re) if dep is not None else dep_re
            pct = c / hh - 1
            r5b = c / c.shift(5) - 1
            r1b = c / c.shift(1) - 1
            cc = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")
            ts = pd.to_datetime(df["timestamp"])
            n = len(df)
            for i in range(0, n, 5):
                if not cc.iloc[i] or pd.isna(dep.iloc[i]):
                    continue
                rec = dict(coin=coin, w=w, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                           dep=dep.iloc[i], pct=pct.iloc[i], r5b=r5b.iloc[i], r1b=r1b.iloc[i],
                           above200=np.nan)
                for h in H:
                    if i + h < n:
                        rec[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]
                        rec[f"t{h}"] = c.iloc[i + h] / c.iloc[i] - 1
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {"n_cases": len(d), "n_days": d["day"].nunique()}
    def clt(sub, y, x):
        s = sub[[y, x, "day"]].dropna()
        if len(s) < 10: return (np.nan, np.nan, len(s))
        X = s[x] - s[x].mean(); b = (X * (s[y] - s[y].mean())).sum() / (X**2).sum()
        e = s[y] - s[y].mean() - b * X
        g = (X * e).groupby(s["day"]).sum()
        se = np.sqrt((g**2).sum()) / (X**2).sum()
        return (b, b / se, len(s))
    hz = []
    for h in H:
        for x in ["dep", "pct", "r5b", "r1b"]:
            b, t, nn = clt(d, f"x{h}", x)
            hz.append(dict(h=h, x=x, slope=b, t=t, n=nn))
    out["slope_by_horizon_and_measure"] = pd.DataFrame(hz)
    d["terc"] = pd.qcut(d["dep"], 3, labels=["shallow", "mid", "deep"])
    out["terciles"] = d.groupby("terc")[[f"x{h}" for h in H] + [f"t{h}" for h in H]].mean().T
    out["terc_counts"] = d["terc"].value_counts()
    bc = []
    for k, sub in d.groupby("coin"):
        b, t, nn = clt(sub, "x5", "dep")
        bc.append(dict(coin=k, slope=b, t=t, n=nn, mean_x5=sub["x5"].mean(), mean_t5=sub["t5"].mean()))
    out["by_coin"] = pd.DataFrame(bc)
    by = []
    for k, sub in d.groupby("year"):
        b, t, nn = clt(sub, "x5", "dep")
        by.append(dict(year=k, slope=b, t=t, n=nn, mean_x5=sub["x5"].mean()))
    out["by_year"] = pd.DataFrame(by)
    d["q5"] = pd.qcut(d["r5b"], 3, labels=["fell", "flat", "rose"])
    out["dep_x_r5b_x5"] = d.pivot_table(index="terc", columns="q5", values="x5", aggfunc="mean")
    out["dep_x_r5b_n"] = d.pivot_table(index="terc", columns="q5", values="x5", aggfunc="count")
    out["dep_x_r5b_x10"] = d.pivot_table(index="terc", columns="q5", values="x10", aggfunc="mean")
    return out

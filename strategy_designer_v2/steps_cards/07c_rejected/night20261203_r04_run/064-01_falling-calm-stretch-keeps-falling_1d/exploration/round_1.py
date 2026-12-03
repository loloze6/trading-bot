def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    for coin, wins in bars.items():
        # drift per horizon: mean non-overlapping h-bar return over all windows
        drift = {}
        for h in H:
            rr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rr) if rr else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r = c.pct_change()
            sma = c.rolling(20).mean()
            sd = r.rolling(20).std()
            z = (c / sma - 1) / sd
            ret5p = c / c.shift(5) - 1
            ret20p = c / c.shift(20) - 1
            low20 = df["low"].rolling(20).min()
            pos = (c - low20) / (df["high"].rolling(20).max() - low20)
            for i in range(0, len(df), 5):
                if df.loc[i, "regime_trend"] != "falling" or df.loc[i, "regime_agitation"] != "calm":
                    continue
                d = {"coin": coin, "win": w, "i": i, "z": z.iloc[i], "fc": df.loc[i, "forecast"],
                     "ret5p": ret5p.iloc[i], "ret20p": ret20p.iloc[i], "pos20": pos.iloc[i],
                     "ts": df.loc[i, "timestamp"], "year": pd.Timestamp(df.loc[i, "timestamp"]).year}
                for h in H:
                    if i + h < len(df):
                        d[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[h]
                        d[f"r{h}"] = c.iloc[i + h] / c.iloc[i] - 1
                    else:
                        d[f"x{h}"] = np.nan; d[f"r{h}"] = np.nan
                rows.append(d)
    t = pd.DataFrame(rows)
    out = {}
    out["n_cases"] = len(t)
    below = t[t["z"] < 0].copy()
    above = t[t["z"] >= 0].copy()
    out["n_below_above"] = f"{len(below)} below, {len(above)} above"
    # by z bins over all falling calm grid cases
    t["zbin"] = pd.cut(t["z"], [-np.inf, -2, -1.5, -1, -0.5, 0, 0.5, 1, np.inf])
    g = t.groupby("zbin")
    tab = pd.DataFrame({"n": g.size()})
    for h in H:
        tab[f"mx{h}%"] = g[f"x{h}"].mean() * 100
        tab[f"t{h}"] = g[f"x{h}"].apply(lambda s: s.mean() / (s.std() / np.sqrt(s.count())) if s.count() > 2 else np.nan)
    out["by_z_bin"] = tab.round(3)
    # slopes of excess return on z, per horizon, below-average cases and all
    sl = []
    for h in H:
        for nm, s in [("below", below), ("all", t)]:
            s2 = s.dropna(subset=["z", f"x{h}"])
            res = stats.linregress(s2["z"], s2[f"x{h}"])
            sl.append({"h": h, "set": nm, "n": len(s2), "slope%": res.slope * 100, "t": res.slope / res.stderr})
    out["slope_on_z"] = pd.DataFrame(sl).round(3)
    # by coin / window/ year for below cases, x5
    for key in ["coin", "year"]:
        g = below.groupby(key)["x5"]
        out[f"below_x5_by_{key}"] = pd.DataFrame({"n": g.count(), "mean%": g.mean() * 100,
            "t": g.apply(lambda s: s.mean() / (s.std() / np.sqrt(s.count())) if s.count() > 2 else np.nan)}).round(3)
    # other situations: prior 5-day return, prior 20 day return, position in 20-day range
    for col in ["ret5p", "ret20p", "pos20"]:
        tt = t.dropna(subset=[col, "x5"]).copy()
        tt["q"] = pd.qcut(tt[col], 5, labels=False, duplicates="drop")
        g = tt.groupby("q")
        out[f"by_{col}_quintile"] = pd.DataFrame({"n": g.size(), "mid": g[col].median(),
            "mx5%": g["x5"].mean() * 100, "mx10%": g["x10"].mean() * 100,
            "t5": g["x5"].apply(lambda s: s.mean() / (s.std() / np.sqrt(s.count())))}).round(3)
    out["overall_raw_r5_mean%"] = round(t["r5"].mean() * 100, 3)
    out["overall_x5_mean%"] = round(t["x5"].mean() * 100, 3)
    return out

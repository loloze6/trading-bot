def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            up = (c.diff() > 0).astype(int)
            run = up.groupby((up == 0).cumsum()).cumsum()
            r360 = (c / c.shift(360) - 1) * 100
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").reset_index(drop=True)
            yr = pd.to_datetime(b["timestamp"]).dt.year.reset_index(drop=True)
            # prior 6-bar gain (size of rise)
            g6 = c / c.shift(6) - 1
            for h in (6, 18):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(c), h)
                for i in idx:
                    if np.isnan(fwd.iloc[i]): continue
                    rows.append((coin, w, h, i, run.iloc[i], r360.iloc[i], fwd.iloc[i], day.iloc[i], yr.iloc[i], g6.iloc[i]))
    df = pd.DataFrame(rows, columns=["coin","w","h","i","run","r360","fwd","day","yr","g6"])
    drift = df.groupby(["coin","h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin","h"])
    df["us"] = -(df["fwd"] - df["drift"])  # unusual move, short direction
    df["fall"] = df["r360"] < -10
    df["rg"] = df["run"].clip(upper=5)

    def ct(s, d):
        x = pd.DataFrame({"s": s, "d": d}).groupby("d")["s"].sum()
        D = len(x); n = len(s)
        if n < 5 or D < 3: return np.nan
        m = s.mean()
        dev = (pd.DataFrame({"s": s - m, "d": d}).groupby("d")["s"].sum())
        se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
        return m / se

    def tab(sub, by):
        out = []
        for k, g in sub.groupby(by):
            out.append({"key": str(k), "n": len(g), "mean_us_%": 100*g["us"].mean(), "t": ct(g["us"], g["day"])})
        return pd.DataFrame(out)

    res = {}
    for h in (6, 18):
        s = df[df.h == h]
        res[f"h{h}_fall_by_run"] = tab(s[s.fall], "rg")
        res[f"h{h}_notfall_by_run"] = tab(s[~s.fall & s.r360.notna()], "rg")
    s = df[(df.h == 6) & df.fall]
    res["h6_fall_run>=2_by_coin"] = tab(s[s.run >= 2], "coin")
    res["h6_fall_run<2_by_coin"] = tab(s[s.run < 2], "coin")
    res["h6_fall_run>=2_by_year"] = tab(s[s.run >= 2], "yr")
    res["h6_fall_run<2_by_year"] = tab(s[s.run < 2], "yr")
    s2 = s[s.run >= 2].copy()
    s2["gq"] = pd.qcut(s2["g6"], 4, labels=False, duplicates="drop")
    res["h6_fall_run>=2_by_prior6bar_gain_quartile"] = tab(s2, "gq")
    s3 = s.copy(); s3["gq"] = pd.qcut(s3["g6"], 4, labels=False, duplicates="drop")
    res["h6_fall_all_by_prior6bar_gain_quartile"] = tab(s3, "gq")
    return res

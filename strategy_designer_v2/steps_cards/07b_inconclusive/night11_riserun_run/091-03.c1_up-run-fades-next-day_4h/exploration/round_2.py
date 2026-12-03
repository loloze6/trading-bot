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
            g6 = c / c.shift(6) - 1
            fwd = c.shift(-6) / c - 1
            # gain of the unbroken run ending at the bar
            rg = pd.Series(np.nan, index=c.index)
            for i in range(len(c)):
                n = int(run.iloc[i])
                if n >= 1 and i - n >= 0:
                    rg.iloc[i] = c.iloc[i] / c.iloc[i - n] - 1
            # usual 6-bar move per window for scaling
            for i in range(0, len(c), 6):
                if np.isnan(fwd.iloc[i]): continue
                rows.append((coin, w, i, run.iloc[i], r360.iloc[i], fwd.iloc[i], day.iloc[i], g6.iloc[i], rg.iloc[i]))
    df = pd.DataFrame(rows, columns=["coin","w","i","run","r360","fwd","day","g6","rgain"])
    st = df.groupby("coin")["fwd"].agg(["mean","std"])
    df = df.join(st, on="coin")
    df["us"] = -(df["fwd"] - df["mean"])
    df["str"] = df["us"] / df["std"]
    df["fall"] = df["r360"] < -10

    def ct(s, d):
        n = len(s)
        if n < 5: return np.nan
        m = s.mean()
        dev = pd.DataFrame({"s": s - m, "d": d}).groupby("d")["s"].sum()
        D = len(dev)
        if D < 3: return np.nan
        se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
        return m / se

    def tab(sub, by):
        out = []
        for k, g in sub.groupby(by):
            out.append({"key": str(k), "n": len(g), "days": g["day"].nunique(),
                        "mean_us_%": 100*g["us"].mean(), "strength": g["str"].mean(),
                        "t": ct(g["us"], g["day"]), "mean_rgain_%": 100*g["rgain"].mean()})
        return pd.DataFrame(out)

    res = {}
    f = df[df.fall]
    r2 = f[f.run >= 2].copy()
    r2["q"] = pd.qcut(r2["rgain"], 4, labels=False, duplicates="drop")
    res["fall_run>=2_by_rungain_quartile"] = tab(r2, "q")
    r1 = f[f.run >= 1].copy()
    r1["q"] = pd.qcut(r1["rgain"], 5, labels=False, duplicates="drop")
    res["fall_run>=1_by_rungain_quintile"] = tab(r1, "q")
    # run length within the upper half of run gain
    r2["hi"] = r2["rgain"] > r2["rgain"].median()
    r2["rl"] = r2["run"].clip(upper=4)
    res["fall_run>=2_by_hi_gain_and_runlen"] = tab(r2, ["hi", "rl"])
    # brief falsifier 3: same 6-bar gain, unbroken run vs mixed
    g = f[f.g6 > 0].copy()
    g["q"] = pd.qcut(g["g6"], 3, labels=False, duplicates="drop")
    g["unbroken"] = g["run"] >= 2
    res["fall_pos6bargain_tercile_by_unbroken"] = tab(g, ["q", "unbroken"])
    # correlation of run gain with unusual move
    sp = r1[["rgain","us"]].dropna()
    from scipy import stats
    rho, p = stats.spearmanr(sp["rgain"], sp["us"])
    res["spearman_rgain_us_fall_run>=1"] = f"rho {rho:.3f}, p {p:.4f}, n {len(sp)}"
    rr = r2[r2.rgain > r2.rgain.median()]
    res["fall_run>=2_hi_gain_by_year"] = tab(rr.assign(yr=pd.to_datetime(rr["day"]).dt.year), "yr")
    res["fall_run>=2_hi_gain_by_coin"] = tab(rr, "coin")
    return res

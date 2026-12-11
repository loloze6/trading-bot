def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            r1 = np.full(n, np.nan); r1[1:] = c[1:]/c[:-1]-1
            for i in range(n):
                rec = {"coin": coin, "win": w, "pos": i,
                       "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                       "fc": b["forecast"].iloc[i]}
                if i >= 10:
                    rec["ret10"] = c[i]/c[i-10]-1
                    d = r1[i-9:i+1]
                    rec["worst"] = np.nanmin(d)
                    rec["n_down"] = np.sum(d < 0)
                if i >= 20:
                    d20 = r1[i-19:i+1]
                    rec["vol20"] = np.nanstd(d20)
                    rec["ret20"] = c[i]/c[i-20]-1
                for h in (1, 3, 5, 10):
                    rec[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    # holding means per coin per h on grid h, over all windows
    hold = {}
    for h in (1, 3, 5, 10):
        g = df[df["pos"] % h == 0]
        hold[h] = g.groupby("coin")[f"f{h}"].mean()
    for h in (1, 3, 5, 10):
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(hold[h])
    fa = df[(df.trend == "falling") & (df.agit == "agitated")].copy()
    fa["share"] = np.where(fa.ret10 < 0, fa.worst / fa.ret10, np.nan)
    fa["worst_z"] = fa.worst / fa.vol20
    fa["depth_z"] = fa.ret10 / (fa.vol20 * np.sqrt(10))
    out = {}
    out["fa coin-days by coin"] = fa.groupby("coin").size()
    def summ(sub, col, h):
        g = sub[sub["pos"] % h == 0].dropna(subset=[col, f"x{h}"])
        if len(g) < 10: return [len(g), np.nan, np.nan, np.nan, np.nan]
        sl = stats.linregress(g[col], g[f"x{h}"])
        t = sl.slope / sl.stderr if sl.stderr > 0 else np.nan
        tm = g[f"x{h}"].mean() / (g[f"x{h}"].std() / np.sqrt(len(g)))
        return [len(g), g[f"x{h}"].mean(), tm, sl.rvalue, t]
    res = {}
    down = fa[fa.ret10 < 0]
    for col in ["share", "worst_z", "worst", "depth_z", "ret10", "n_down", "ret20"]:
        for h in (1, 3, 5, 10):
            res[f"{col} h{h}"] = summ(down, col, h)
    out["fall<0: n, mean excess, t mean, corr, slope t"] = pd.DataFrame(res, index=["n", "mean_x", "t_mean", "corr", "slope_t"]).T
    # quintile buckets on h5 grid
    g5 = down[down["pos"] % 5 == 0].dropna(subset=["x5"])
    for col in ["share", "worst_z", "depth_z"]:
        q = pd.qcut(g5[col], 4, labels=False, duplicates="drop")
        out[f"quartiles {col} h5"] = g5.groupby(q).agg(n=("x5", "size"), lo=(col, "min"), hi=(col, "max"), mean_x5=("x5", "mean"), med=("x5", "median"), pos=("x5", lambda s: (s > 0).mean()))
    # compare down vs not down in fa
    g5a = fa[fa["pos"] % 5 == 0].dropna(subset=["x5", "ret10"])
    out["fa h5 by ret10<0"] = g5a.groupby(g5a.ret10 < 0)["x5"].agg(["size", "mean", "median"])
    g5["year_w"] = g5["win"]
    out["down h5 by window"] = g5.groupby("win")["x5"].agg(["size", "mean"])
    out["down h5 by coin"] = g5.groupby("coin")["x5"].agg(["size", "mean"])
    return out

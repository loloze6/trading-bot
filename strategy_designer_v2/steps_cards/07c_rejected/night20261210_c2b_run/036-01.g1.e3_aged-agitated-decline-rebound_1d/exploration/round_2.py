def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    # what does debug_info.components look like on falling agitated bars
    samp = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            m = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            if m.any():
                v = b.loc[m, "debug_info.components"].iloc[0]
                samp.append(f"{coin}:{type(v).__name__}:{str(v)[:150]}")
    out["components_sample"] = " | ".join(samp[:2])
    res = {}
    for H in (1, 3, 5, 10):
        rows = []
        for coin, wins in data["bars"].items():
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values.astype(float); n = len(b)
                r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
                s = pd.Series(r1)
                sd20 = s.rolling(20, min_periods=15).std().shift(1).values
                sd10 = s.rolling(10, min_periods=8).std().values
                sd40 = s.rolling(40, min_periods=30).std().values
                cs = pd.Series(c)
                hi20 = cs.rolling(20, min_periods=10).max().values
                fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
                for i in range(0, n, H):
                    if i + H >= n: continue
                    rows.append({"coin": coin, "fa": fa[i],
                        "f": c[i + H] / c[i] - 1,
                        "z1": r1[i] / sd20[i] if sd20[i] and not np.isnan(sd20[i]) else np.nan,
                        "r5": c[i] / c[i - 5] - 1 if i >= 5 else np.nan,
                        "r20": c[i] / c[i - 20] - 1 if i >= 20 else np.nan,
                        "dd20": c[i] / hi20[i] - 1,
                        "volratio": sd10[i] / sd40[i] if sd40[i] else np.nan})
        df = pd.DataFrame(rows)
        df["x"] = df["f"] - df.groupby("coin")["f"].transform("mean")
        fa = df[df.fa]
        res[f"h{H}_fa_n"] = len(fa)
        res[f"h{H}_fa_mean_x"] = fa["x"].mean()
        res[f"h{H}_fa_t_x"] = fa["x"].mean() / (fa["x"].std() / np.sqrt(len(fa)))
        res[f"h{H}_fa_mean_total"] = fa["f"].mean()
        for v, sign in (("z1", -1), ("r5", -1), ("r20", -1), ("dd20", -1), ("volratio", 1)):
            s2 = fa.dropna(subset=[v, "x"])
            if len(s2) > 8:
                lr = stats.linregress(sign * s2[v], s2["x"])
                res[f"h{H}_slope_t_{v}"] = lr.slope / lr.stderr
                med = s2[v].median()
                strong = s2[(sign * s2[v]) > (sign * med)]["x"]; weak = s2[(sign * s2[v]) <= (sign * med)]["x"]
                res[f"h{H}_strong_minus_weak_{v}"] = strong.mean() - weak.mean()
        # nonfa comparison for z1 at H
        nf = df[~df.fa].dropna(subset=["z1"])
        lr = stats.linregress(-nf["z1"], nf["x"])
        res[f"h{H}_nonFA_slope_t_z1"] = lr.slope / lr.stderr
    out["grid_results"] = pd.Series(res)
    return out

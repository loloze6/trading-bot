def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    H = [5, 10]
    rows = []
    for coin, wins in bars.items():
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
            r5p = c / c.shift(5) - 1
            z5 = r5p / (sd * np.sqrt(5))
            for i in range(0, len(df), 5):
                if df.loc[i, "regime_trend"] != "falling" or df.loc[i, "regime_agitation"] != "calm":
                    continue
                d = {"coin": coin, "win": w, "z": z.iloc[i], "z5": z5.iloc[i], "fc": df.loc[i, "forecast"],
                     "day": pd.Timestamp(df.loc[i, "timestamp"]).normalize(),
                     "year": pd.Timestamp(df.loc[i, "timestamp"]).year}
                for h in H:
                    d[f"x{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[h]) if i + h < len(df) else np.nan
                rows.append(d)
    t = pd.DataFrame(rows)
    out = {}
    out["corr_fc_z"] = round(t[["fc", "z"]].dropna().corr().iloc[0, 1], 3)
    def daytt(s, col):
        s = s.dropna(subset=[col])
        g = s.groupby("day")[col].sum()
        n = len(s)
        m = s[col].mean()
        se = np.sqrt((g - g.index.map(s.groupby("day")[col].count()) * m).pow(2).sum()) / n
        return m, m / se if se > 0 else np.nan, n, s["day"].nunique()
    res = []
    for nm, col in [("z", "z"), ("z5", "z5")]:
        for h in H:
            s = t.dropna(subset=[col, f"x{h}"])
            lr = stats.linregress(s[col], s[f"x{h}"])
            res.append({"var": nm, "h": h, "n": len(s), "slope%": lr.slope * 100, "t": lr.slope / lr.stderr,
                        "spearman": stats.spearmanr(s[col], s[f"x{h}"]).correlation})
            q = s.copy()
            q["q"] = pd.qcut(q[col], 3, labels=False)
            for k in range(3):
                m, tt, n, nd = daytt(q[q["q"] == k], f"x{h}")
                res.append({"var": f"{nm}_tercile{k}", "h": h, "n": n, "slope%": m * 100, "t": tt,
                            "spearman": q[q["q"] == k][col].median()})
    out["slopes_terciles"] = pd.DataFrame(res).round(3)
    # deep z (lowest tercile) by coin and by year, 10d
    s = t.dropna(subset=["z", "x10"]).copy()
    cut = s["z"].quantile(1/3)
    deep = s[s["z"] <= cut]
    out["deep_cut_z"] = round(cut, 3)
    for key in ["coin", "year", "win"]:
        g = deep.groupby(key)["x10"]
        out[f"deep_x10_by_{key}"] = pd.DataFrame({"n": g.count(), "mean%": g.mean() * 100}).round(2)
    # z5 lowest tercile by coin/year x5
    s5 = t.dropna(subset=["z5", "x5"]).copy()
    c5 = s5["z5"].quantile(1/3)
    d5 = s5[s5["z5"] <= c5]
    for key in ["coin", "year"]:
        g = d5.groupby(key)["x5"]
        out[f"z5deep_x5_by_{key}"] = pd.DataFrame({"n": g.count(), "mean%": g.mean() * 100}).round(2)
    return out

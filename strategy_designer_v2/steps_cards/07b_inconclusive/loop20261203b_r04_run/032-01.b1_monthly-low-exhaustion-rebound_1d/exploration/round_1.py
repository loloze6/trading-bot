def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        # drift per horizon
        drift = {}
        for h in (3, 7, 14):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = (np.mean(rs), np.std(rs, ddof=1))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            prior_low = c.shift(1).rolling(30, min_periods=30).min()
            depth = c / prior_low - 1
            ts = pd.to_datetime(b["timestamp"])
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            fc = b["forecast"].fillna(0)
            for i in range(len(b)):
                if not reg.iloc[i] or np.isnan(depth.iloc[i]):
                    continue
                r = {"coin": coin, "win": w, "year": ts.iloc[i].year, "i": i,
                     "depth": depth.iloc[i], "fc": fc.iloc[i],
                     "day": ts.iloc[i].normalize()}
                for h in (3, 7, 14):
                    if i + h < len(b):
                        r[f"x{h}"] = (c.iloc[i + h] / c.iloc[i] - 1) - drift[h][0]
                        r[f"s{h}"] = r[f"x{h}"] / drift[h][1]
                        r[f"g{h}"] = (i % h == 0)
                    else:
                        r[f"x{h}"] = np.nan
                        r[f"g{h}"] = False
                rows.append(r)
    df = pd.DataFrame(rows)
    df["brk"] = df["depth"] < 0
    def summ(d, col):
        d = d.dropna(subset=[col])
        if len(d) < 3:
            return pd.Series({"n": len(d), "mean": np.nan, "t_day": np.nan})
        g = d.groupby("day")[col].apply(lambda s: (s - d[col].mean()).sum())
        se = np.sqrt((g ** 2).sum()) / len(d) * np.sqrt(len(g) / max(len(g) - 1, 1))
        return pd.Series({"n": len(d), "days": len(g), "mean": d[col].mean(), "t_day": d[col].mean() / se if se > 0 else np.nan})
    res = {}
    for h in (3, 7, 14):
        g = df[df[f"g{h}"]]
        res[f"h{h} break"] = summ(g[g.brk], f"x{h}")
        res[f"h{h} nobreak"] = summ(g[~g.brk], f"x{h}")
        res[f"h{h} all"] = summ(g, f"x{h}")
    out["by horizon (grid, regime)"] = pd.DataFrame(res).T
    g7 = df[df["g7"] & df["brk"]].dropna(subset=["x7"])
    g7 = g7.assign(dq=pd.qcut(g7["depth"], 3, labels=["deep", "mid", "shallow"]))
    out["h7 break by depth tercile"] = g7.groupby("dq")[["x7", "depth"]].agg(["mean", "count"])
    out["h7 break by coin"] = g7.groupby("coin")["x7"].agg(["mean", "count"])
    out["h7 break by year"] = g7.groupby("year")["x7"].agg(["mean", "count"])
    # all regime break bars (overlapping) as an informative check on depth grading
    b = df[df.brk].dropna(subset=["x7"])
    out["all break bars depth vs x7 spearman"] = float(stats.spearmanr(b["depth"], b["x7"]).correlation)
    out["n all break bars"] = len(b)
    g14 = df[df["g14"] & df["brk"]].dropna(subset=["x14"])
    out["h14 break by coin"] = g14.groupby("coin")["x14"].agg(["mean", "count"])
    out["h7 break median, share>0"] = pd.Series({"median": g7["x7"].median(), "share_pos": (g7["x7"] > 0).mean()})
    return out

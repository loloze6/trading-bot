def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    drift = {}
    rows = []
    for coin, wins in data["bars"].items():
        for h in [5, 10]:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c / c.shift(1) - 1
            sc1 = r1 / r1.rolling(60, min_periods=30).std()
            r5 = c / c.shift(5) - 1
            sc5 = r5 / r5.abs().rolling(60, min_periods=30).mean()
            r20 = c / c.shift(20) - 1
            sc20 = r20 / r20.abs().rolling(120, min_periods=60).mean()
            fc = b["forecast"]
            raw = b.get("debug_info.components.swing_rise.last_history_value")
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            n = len(b)
            for i in range(n):
                if not rc.iloc[i]:
                    continue
                d = {"coin": coin, "win": w, "pos": i, "sc1": sc1.iloc[i], "sc5": sc5.iloc[i], "sc20": sc20.iloc[i],
                     "fc": fc.iloc[i], "raw": raw.iloc[i] if raw is not None else np.nan,
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year, "day": str(b["timestamp"].iloc[i])[:10]}
                for h in [5, 10]:
                    d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)] if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    # robustness across grid offsets: spearman of sc5, sc1, fc vs f10 and top-quintile mean minus rest
    res = []
    for h in [5, 10]:
        for off in range(h):
            g = df[(df["pos"] % h == off)].dropna(subset=[f"f{h}", "sc5", "sc1"])
            for v in ["sc1", "sc5", "sc20", "fc"]:
                gg = g.dropna(subset=[v])
                if len(gg) < 10:
                    continue
                q = gg[v] >= gg[v].quantile(0.8)
                res.append({"h": h, "off": off, "var": v, "n": len(gg),
                            "rho": stats.spearmanr(gg[v], gg[f"f{h}"]).correlation,
                            "top20_minus_rest": gg.loc[q, f"f{h}"].mean() - gg.loc[~q, f"f{h}"].mean()})
    r = pd.DataFrame(res)
    out["mean over grid offsets"] = r.groupby(["h", "var"])[["n", "rho", "top20_minus_rest"]].mean()
    out["share of offsets rho>0"] = r.groupby(["h", "var"])["rho"].apply(lambda x: (x > 0).mean())
    # day-clustered t of rising-side slope on sc1 (sc1>0) at h=5 offset 0 & pooled offsets summary
    res = []
    for v in ["sc1", "sc5"]:
        for h in [5, 10]:
            g = df[(df["pos"] % h == 0) & (df[v] > 0)].dropna(subset=[f"f{h}", v])
            x = g[v] - g[v].mean(); y = g[f"f{h}"]
            b1 = (x * y).sum() / (x * x).sum()
            e = y - y.mean() - b1 * x
            s = (x * e).groupby(g["day"]).sum()
            se = np.sqrt((s ** 2).sum()) / (x * x).sum()
            res.append({"var": v, "h": h, "n": len(g), "days": g["day"].nunique(), "slope": b1, "t": b1 / se})
    out["rise side slope, day-clustered"] = pd.DataFrame(res)
    # top-quintile sc1 rises at h10 by coin and year (offset 0..9 pooled counted per offset mean)
    g = df.dropna(subset=["f10", "sc1"]).copy()
    g["top"] = g["sc1"] >= g["sc1"].quantile(0.8)
    out["sc1 top20 vs rest h10 all offsets by coin (overlapping, descriptive)"] = g.groupby(["coin", "top"])["f10"].mean().unstack()
    out["same by year"] = g.groupby(["year", "top"])["f10"].mean().unstack()
    # forecast vs raw: how many grid cases does the strategy's forecast keep
    g0 = df[df["pos"] % 10 == 0]
    out["fc>0 share / raw>0 share h10 grid"] = pd.Series({"n": len(g0), "fc>0": (g0["fc"] > 0).mean(), "sc5>0": (g0["sc5"] > 0).mean(),
                                                         "corr fc,sc5": g0["fc"].corr(g0["sc5"])})
    return out

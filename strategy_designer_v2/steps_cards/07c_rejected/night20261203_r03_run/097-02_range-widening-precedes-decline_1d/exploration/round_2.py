def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [5, 10, 20]
    drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            c = b["close"].values
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                allr[h] += list(c[idx + h] / c[idx] - 1)
        drift[coin] = {h: (np.mean(allr[h]) if allr[h] else np.nan) for h in H}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            hl = (b["high"] - b["low"]).replace(0, np.nan)
            clv = ((b["close"] - b["low"]) / hl)  # 1 = close at high
            clv10 = clv.rolling(10).mean()
            ret10 = b["close"].pct_change(10)
            dn = (b["close"].diff() < 0).astype(float)
            rngd = ((b["high"] - b["low"]) / b["close"])
            downrng = (rngd * dn).rolling(10).sum() / rngd.rolling(10).sum()
            raw = b["debug_info.components.range_widening.last_history_value"]
            n = len(b)
            for i in range(n):
                if not (b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "calm"):
                    continue
                d = {"coin": coin, "w": w, "raw": raw.iloc[i], "clv10": clv10.iloc[i], "ret10": ret10.iloc[i],
                     "downrng": downrng.iloc[i], "day": str(pd.Timestamp(b.loc[i, "timestamp"]).date())}
                for h in H:
                    d[f"g{h}"] = (i % h == 0)
                    d[f"x{h}"] = (c[i + h] / c[i] - 1 - drift[coin][h]) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    def ct(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 3:
            return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean%": np.nan, "t_day": np.nan})
        m = g[col].mean()
        s = (g[col] - m).groupby(g["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / max(G - 1, 1)) / len(g)
        return pd.Series({"n": len(g), "days": G, "mean%": 100 * m, "t_day": m / se if se > 0 else np.nan})
    out = {}
    res = []
    for h in H:
        s = df[df[f"g{h}"]].dropna(subset=["raw", f"x{h}"]).copy()
        s["q"] = pd.qcut(s["raw"], 5, labels=False)
        for q, g in s.groupby("q"):
            res.append({"h": h, "q": q, "raw": g["raw"].mean(), **ct(g, f"x{h}").to_dict()})
        r, p = stats.spearmanr(s["raw"], s[f"x{h}"])
        res.append({"h": h, "q": "rho", "raw": r, "n": len(s), "days": np.nan, "mean%": p, "t_day": np.nan})
    out["raw_quintile_ct"] = pd.DataFrame(res)
    res = []
    for h in [5, 10]:
        s = df[df[f"g{h}"] & (df["raw"] > 0)].dropna(subset=[f"x{h}", "clv10", "downrng", "ret10"]).copy()
        for var in ["clv10", "downrng", "ret10"]:
            s["b"] = pd.qcut(s[var], 3, labels=False, duplicates="drop")
            for q, g in s.groupby("b"):
                res.append({"h": h, "var": var, "tercile": q, "val": g[var].mean(), **ct(g, f"x{h}").to_dict()})
            r, p = stats.spearmanr(s[var], s[f"x{h}"])
            res.append({"h": h, "var": var, "tercile": "rho", "val": r, "n": len(s), "days": np.nan, "mean%": p, "t_day": np.nan})
    out["widening_split"] = pd.DataFrame(res)
    res = []
    for h in [5, 10]:
        s = df[df[f"g{h}"]].dropna(subset=[f"x{h}", "downrng", "clv10"]).copy()
        for var in ["downrng", "clv10"]:
            s["b"] = pd.qcut(s[var], 5, labels=False, duplicates="drop")
            for q, g in s.groupby("b"):
                res.append({"h": h, "var": var, "q": q, "val": g[var].mean(), **ct(g, f"x{h}").to_dict()})
    out["all_rc_downrange_clv"] = pd.DataFrame(res)
    s = df[df["g10"]].dropna(subset=["raw", "x10"]).copy()
    s["half"] = np.where(s["raw"] > 0, "widening", "shrinking")
    out["h10_by_coin_half"] = s.groupby(["coin", "half"]).apply(lambda g: ct(g, "x10")).reset_index()
    out["h10_by_window_half"] = s.groupby(["w", "half"]).apply(lambda g: ct(g, "x10")).reset_index()
    return out

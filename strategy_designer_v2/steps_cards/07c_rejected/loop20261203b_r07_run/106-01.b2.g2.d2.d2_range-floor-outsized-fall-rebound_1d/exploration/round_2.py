def explore(data):
    import pandas as pd, numpy as np, ast, json
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in (1, 2, 3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20, min_periods=15).mean().shift(1)
            r2 = c.pct_change(2)
            hi = b["high"].rolling(20, min_periods=10).max()
            lo = b["low"].rolling(20, min_periods=10).min()
            pos = (c - lo) / (hi - lo)
            # depth below sma200 from debug when recorded
            dep = []
            for v in b["debug_info.components"]:
                d = np.nan
                try:
                    obj = v if isinstance(v, dict) else (json.loads(v) if isinstance(v, str) else None)
                except Exception:
                    try:
                        obj = ast.literal_eval(v)
                    except Exception:
                        obj = None
                if isinstance(obj, dict) and "depth_below_ma" in obj:
                    try:
                        d = float(obj["depth_below_ma"].get("last_history_value"))
                    except Exception:
                        d = np.nan
                dep.append(d)
            n = len(b)
            for h in (1, 2, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(n) % h) == 0
                rows.append(pd.DataFrame({
                    "coin": coin, "win": w, "h": h,
                    "year": pd.to_datetime(b["timestamp"]).dt.year,
                    "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                    "r1": r1, "z": r1 / mabs, "z2": r2 / (mabs * np.sqrt(2)), "pos": pos,
                    "dep": dep, "fc": b["forecast"], "fwd": fwd, "un": fwd - drift[h],
                    "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                    "grid": grid}))
    D = pd.concat(rows)
    D = D[D["reg"] & D["grid"] & D["fwd"].notna()].copy()

    def summ(g):
        x = g["un"].dropna()
        dd = g.groupby("day")["un"].sum()
        t = x.mean() / (dd.std(ddof=1) * np.sqrt(len(dd)) / len(x)) if len(dd) > 2 else np.nan
        return pd.Series({"n": len(x), "days": len(dd), "mean_un%": 100 * x.mean(), "t_day": t,
                          "mean_tot%": 100 * g["fwd"].mean()})

    def spear(g, col):
        g = g.dropna(subset=[col, "un"])
        if len(g) < 8:
            return pd.Series({"n": len(g), "rho": np.nan, "p": np.nan})
        r, p = stats.spearmanr(g[col], g["un"])
        return pd.Series({"n": len(g), "rho": r, "p": p})

    Dn = D[D["r1"] < 0].dropna(subset=["z"]).copy()
    Dn["fall"] = -Dn["z"]
    Dn["fb"] = pd.cut(Dn["fall"], [0, 0.5, 1, 1.5, 2.5, 99], labels=["<0.5", "0.5-1", "1-1.5", "1.5-2.5", ">2.5"])
    out["down days: by fall in usual moves, h"] = Dn.groupby(["h", "fb"]).apply(summ)
    out["down days: spearman fall vs un, by h"] = Dn.groupby("h").apply(lambda g: spear(g, "fall"))
    Du = D[D["r1"] > 0].dropna(subset=["z"]).copy()
    out["up days: spearman z vs un, by h"] = Du.groupby("h").apply(lambda g: spear(g, "z"))
    Dn["neg_pos"] = -Dn["pos"]
    out["down days: spearman lowness-in-range vs un, by h"] = Dn.groupby("h").apply(lambda g: spear(g, "neg_pos"))
    big = Dn[Dn["fall"] > 1.5]
    out["big falls (>1.5 usual) by coin, h1/h3"] = big[big.h.isin([1, 3])].groupby(["h", "coin"]).apply(summ)
    out["big falls (>1.5 usual) by year, h1/h3"] = big[big.h.isin([1, 3])].groupby(["h", "year"]).apply(summ)
    D2 = D.dropna(subset=["z2"]).copy()
    D2 = D2[D2["z2"] < 0]
    D2["fall2"] = -D2["z2"]
    out["2-day falls: spearman vs un, by h"] = D2.groupby("h").apply(lambda g: spear(g, "fall2"))
    A = D[(D["fc"] > 0)].dropna(subset=["dep"]).copy()
    A["deep"] = -A["dep"]
    out["active: dep recorded count by h"] = A.groupby("h").size()
    out["active: spearman depth-below-mean vs un"] = A.groupby("h").apply(lambda g: spear(g, "deep"))
    return out

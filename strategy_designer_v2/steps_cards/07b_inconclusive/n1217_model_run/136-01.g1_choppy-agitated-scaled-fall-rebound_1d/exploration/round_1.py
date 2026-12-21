def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (1, 2, 3, 5):
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            r1 = pd.Series(c).pct_change()
            sd = r1.rolling(20, min_periods=15).std()
            z = (r1 / sd).values
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            cl = ((b["close"] - b["low"]) / rng).values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            reg = (b["regime_trend"] + "_" + b["regime_agitation"]).values
            for i in range(0, n, 2):
                d = {"coin": coin, "win": w, "year": yr[i], "day": day[i], "fc": b["forecast"].iloc[i],
                     "z": z[i], "cl": cl[i], "reg": reg[i]}
                for h in (1, 2, 3, 5):
                    d[f"x{h}"] = (c[i + h] / c[i] - 1 - drift[(coin, h)]) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    ca = df[df.reg == "choppy_agitated"]
    cases = ca[ca.fc > 0]
    out = {}
    def summ(g, col="x2"):
        s = g[col].dropna()
        return pd.Series({"n": len(s), "mean%": 100 * s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    out["cases_by_horizon"] = pd.DataFrame({h: summ(cases, f"x{h}") for h in (1, 2, 3, 5)}).T
    out["cases_by_coin"] = cases.groupby("coin").apply(summ)
    out["cases_by_year"] = cases.groupby("year").apply(summ)
    out["cases_by_fc_tercile"] = cases.groupby(pd.qcut(cases.fc, 3, labels=["low", "mid", "high"])).apply(summ)
    out["cases_by_closeloc"] = cases.groupby(pd.cut(cases.cl, [-0.01, 0.33, 0.66, 1.01])).apply(summ)
    ca2 = ca.dropna(subset=["z"])
    out["choppyagit_by_z_bucket"] = ca2.groupby(pd.cut(ca2.z, [-99, -2, -1, -0.5, 0, 0.5, 1, 99])).apply(summ)
    allr = df.dropna(subset=["z"])
    for rg in ["falling_agitated", "falling_calm", "choppy_calm", "rising_agitated", "rising_calm"]:
        g = allr[allr.reg == rg]
        out[f"{rg}_z_bucket"] = g.groupby(pd.cut(g.z, [-99, -2, -1, -0.5, 0, 99])).apply(summ)
    # slope of x2 on -z for down days, choppy (both agitations)
    for name, g in {"choppy_all_down": allr[(allr.reg.str.startswith("choppy")) & (allr.z < 0)],
                    "choppyagit_down": allr[(allr.reg == "choppy_agitated") & (allr.z < 0)]}.items():
        g = g.dropna(subset=["x2"])
        sl = stats.linregress(-g.z, g.x2)
        out[f"slope_{name}"] = f"slope {sl.slope:.5f} t {sl.slope/sl.stderr:.2f} n {len(g)}"
    return out

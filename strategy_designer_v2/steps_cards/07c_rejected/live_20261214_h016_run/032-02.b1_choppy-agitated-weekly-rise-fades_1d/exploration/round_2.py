def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            hi = b["high"].astype(float).values; lo = b["low"].astype(float).values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            n = len(c)
            lr = np.r_[np.nan, np.diff(np.log(c))]
            vol = pd.Series(lr).rolling(60, min_periods=20).std().values
            for i in range(n):
                r = {"coin": coin, "win": w, "pos": i, "year": yr[i],
                     "reg": f'{b["regime_trend"].iat[i]} {b["regime_agitation"].iat[i]}',
                     "vol": vol[i]}
                for p in (1, 2, 3, 5, 7):
                    r[f"past{p}"] = c[i]/c[i-p]-1 if i-p >= 0 else np.nan
                if i >= 6:
                    h7 = hi[i-6:i+1].max(); l7 = lo[i-6:i+1].min()
                    r["loc7"] = (c[i]-l7)/(h7-l7) if h7 > l7 else np.nan
                else:
                    r["loc7"] = np.nan
                for h in (1, 2, 3, 5, 7):
                    r[f"fwd{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    for h in (1, 2, 3, 5, 7):
        g = df[df["pos"] % h == 0]
        df[f"ex{h}"] = df[f"fwd{h}"] - df["coin"].map(g.groupby("coin")[f"fwd{h}"].mean())
    out = {}
    ca = df[df["reg"] == "choppy agitated"]
    # rises only, short side: graded slope of ex on standardized rise, and mean ex (short sign)
    res = []
    for p in (1, 2, 3, 5, 7):
        for h in (1, 2, 3, 5, 7):
            s = ca[(ca["pos"] % h == 0) & (ca[f"past{p}"] > 0)].dropna(subset=[f"past{p}", f"ex{h}", "vol"])
            z = s[f"past{p}"] / (s["vol"]*np.sqrt(p))
            sl = stats.linregress(z, s[f"ex{h}"])
            m = -s[f"ex{h}"]
            res.append({"past": p, "h": h, "n": len(s), "slope_z": sl.slope, "t_slope": sl.slope/sl.stderr,
                        "short_ex_mean": m.mean(), "t_mean": m.mean()/(m.std()/np.sqrt(len(m)))})
    out["ca_rises_grid"] = pd.DataFrame(res)
    # all regimes, past3 rise -> fwd1 for comparison
    res = []
    for reg, s in df[(df["past3"] > 0)].dropna(subset=["past3", "ex1", "vol"]).groupby("reg"):
        if len(s) < 50: continue
        z = s["past3"]/(s["vol"]*np.sqrt(3)); sl = stats.linregress(z, s["ex1"])
        res.append({"reg": reg, "n": len(s), "t_slope": sl.slope/sl.stderr, "short_ex1": -s["ex1"].mean()})
    out["all_reg_past3rise_fwd1"] = pd.DataFrame(res)
    # CA, close location in 7-day range after a 7-day rise, fwd 1 and 3
    s = ca[(ca["past7"] > 0)].dropna(subset=["loc7", "ex1"]).copy()
    s["lq"] = pd.qcut(s["loc7"], 4, labels=False, duplicates="drop")
    out["ca_rise7_loc7_fwd1"] = s.groupby("lq").agg(n=("ex1", "size"), loc=("loc7", "mean"),
                                                   ex1=("ex1", "mean"), ex3=("ex3", "mean"))
    # CA past3 rise -> fwd1 by coin and year
    s = ca[(ca["past3"] > 0)].dropna(subset=["ex1", "vol"]).copy()
    s["z"] = s["past3"]/(s["vol"]*np.sqrt(3))
    s["zq"] = pd.qcut(s["z"], 4, labels=False)
    out["ca_past3rise_quart_fwd1"] = s.groupby("zq").agg(n=("ex1", "size"), z=("z", "mean"),
                                                        ex1=("ex1", "mean"), ex2=("ex2", "mean"))
    out["ca_past3rise_by_coin"] = s.groupby("coin").apply(lambda t: pd.Series({"n": len(t),
        "corr_z_ex1": t["z"].corr(t["ex1"]), "ex1": t["ex1"].mean()}))
    out["ca_past3rise_by_year"] = s.groupby("year").apply(lambda t: pd.Series({"n": len(t),
        "corr_z_ex1": t["z"].corr(t["ex1"]), "ex1": t["ex1"].mean()}))
    return out

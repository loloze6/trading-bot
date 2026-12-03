def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    coinmeans = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (1,3,5,10,20)}
        for w, b in wins.items():
            c = b["close"].values
            n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i+h]/c[i]-1)
        coinmeans[coin] = {h: np.mean(v) if v else np.nan for h, v in allr.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            age = b.get("debug_info.components.agit_age.last_history_value")
            if age is None:
                continue
            fc = b["forecast"].values
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            ts = pd.to_datetime(b["timestamp"])
            hi = pd.Series(c).rolling(90, min_periods=20).max().values
            lo_idx = pd.Series(c).rolling(30, min_periods=5).apply(lambda x: len(x)-1-np.argmin(x), raw=True).values
            # age of falling trend inside window
            fall = (b["regime_trend"] == "falling").astype(int).values
            fage = np.zeros(n); run = 0
            for i in range(n):
                run = run + 1 if fall[i] else 0
                fage[i] = run
            for i in range(0, n - 5, 5):
                if not reg.iloc[i] or not (age.iloc[i] > 0):
                    continue
                r = {"coin": coin, "win": w, "year": ts.iloc[i].year, "age": age.iloc[i], "fc": fc[i],
                     "depth": c[i]/hi[i]-1 if hi[i] == hi[i] else np.nan,
                     "sincelow": lo_idx[i], "fallage_inwin": fage[i],
                     "ret5_prev": c[i]/c[i-5]-1 if i >= 5 else np.nan,
                     "day": ts.iloc[i].normalize()}
                for h in (1,3,5,10,20):
                    if i + h < n:
                        r[f"x{h}"] = c[i+h]/c[i]-1 - coinmeans[coin][h]
                        r[f"t{h}"] = c[i+h]/c[i]-1
                rows.append(r)
    d = pd.DataFrame(rows)
    out["n_cases"] = len(d)
    def tm(s):
        s = s.dropna()
        return pd.Series({"n": len(s), "mean": s.mean(), "t": s.mean()/(s.std(ddof=1)/np.sqrt(len(s))) if len(s) > 2 else np.nan})
    d["ageq"] = pd.qcut(d["age"], 4, labels=False, duplicates="drop")
    out["by_age_quartile_x5"] = d.groupby("ageq").agg(n=("x5","count"), age_min=("age","min"), age_max=("age","max"),
                                                    x5=("x5","mean"), x10=("x10","mean"), x20=("x20","mean"), t5=("t5","mean"))
    hz = {}
    for h in (1,3,5,10,20):
        s = d[[f"x{h}","age"]].dropna()
        sl = stats.linregress(s["age"], s[f"x{h}"])
        sp = stats.spearmanr(s["age"], s[f"x{h}"])
        hz[h] = {"n": len(s), "mean_x": s[f"x{h}"].mean(), "slope_per100d": sl.slope*100, "t_slope": sl.slope/sl.stderr, "spearman": sp.correlation}
    out["slope_by_horizon"] = pd.DataFrame(hz).T
    out["by_coin"] = d.groupby("coin").agg(n=("x5","count"), age_mean=("age","mean"), x5=("x5","mean"),
                                           corr=("x5", lambda s: np.corrcoef(s.dropna(), d.loc[s.dropna().index,"age"])[0,1] if s.notna().sum()>3 else np.nan))
    out["by_year"] = d.groupby("year").agg(n=("x5","count"), age_mean=("age","mean"), x5=("x5","mean"),
                                           corr=("x5", lambda s: np.corrcoef(s.dropna(), d.loc[s.dropna().index,"age"])[0,1] if s.notna().sum()>3 else np.nan))
    s = d[["x5","age","depth","sincelow","ret5_prev"]].dropna()
    X = np.column_stack([np.ones(len(s)), s["age"], s["depth"], s["sincelow"]])
    beta, *_ = np.linalg.lstsq(X, s["x5"].values, rcond=None)
    resid = s["x5"].values - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var(ddof=4)
    out["multi_x5_on_age_depth_sincelow"] = pd.DataFrame({"beta": beta, "t": beta/np.sqrt(np.diag(cov))}, index=["const","age","depth","sincelow"])
    out["corr_matrix"] = s.corr()
    d["dq"] = pd.qcut(d["depth"], 4, labels=False, duplicates="drop")
    out["age_x_depth_x5"] = d.pivot_table(index="ageq", columns="dq", values="x5", aggfunc="mean")
    out["age_x_depth_n"] = d.pivot_table(index="ageq", columns="dq", values="x5", aggfunc="count")
    return out

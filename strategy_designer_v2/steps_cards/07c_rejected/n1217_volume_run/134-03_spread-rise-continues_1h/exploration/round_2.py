def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values.astype(float)
            n = len(b)
            s_v = pd.Series(v)
            top2 = s_v.rolling(24).apply(lambda x: np.sort(x)[-2:].sum() / x.sum() if x.sum() > 0 else np.nan, raw=True).values
            even = (s_v.rolling(24).median() / s_v.rolling(24).mean()).values
            r1 = pd.Series(c).pct_change()
            sd24 = (r1.rolling(24*30, min_periods=24*10).std() * np.sqrt(24)).values
            for i in range(0, n, 48):
                if i < 24: continue
                rise = c[i] / c[i-24] - 1
                d = {"coin": coin, "win": w, "ts": b["timestamp"].iloc[i], "rise": rise,
                     "rise_z": rise / sd24[i] if sd24[i] > 0 else np.nan,
                     "top2": top2[i], "even": even[i],
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i]}
                for h in (24, 48, 96):
                    d[f"f{h}"] = c[i+h] / c[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    for h in (24, 48, 96):
        df[f"x{h}"] = df[f"f{h}"] - df.groupby("coin")[f"f{h}"].transform("mean")
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year

    def tcl(sub, col):
        s = sub[[col, "day"]].dropna()
        if len(s) < 10: return np.nan
        m = s[col].mean()
        g = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((g**2).sum()) / len(s)
        return m / se if se > 0 else np.nan

    def summ(gb):
        out = {}
        for k, sub in gb:
            r = {"n": len(sub)}
            for h in (24, 48, 96):
                r[f"m{h}%"] = round(sub[f"x{h}"].mean()*100, 3)
                r[f"t{h}"] = round(tcl(sub, f"x{h}"), 2)
            out[str(k)] = r
        return pd.DataFrame(out).T

    dn = df[df["rise"] < 0].copy()
    dn["fallq"] = pd.qcut(-dn["rise_z"], 5, labels=["q1small", "q2", "q3", "q4", "q5large"])
    res = {}
    res["down by fall size quintile"] = summ(dn.groupby("fallq", observed=True))
    big = dn[dn["fallq"].isin(["q4", "q5large"])].copy()
    big["evq"] = pd.qcut(big["top2"], 3, labels=["even", "mid", "burst"])
    res["large falls (top 40%) by conc"] = summ(big.groupby("evq", observed=True))
    big["spread_side"] = np.where(big["top2"] < 0.5, "top2<0.5", "top2>=0.5")
    res["large falls by top2<0.5"] = summ(big.groupby("spread_side"))
    res["large falls by trend"] = summ(big.groupby("trend"))
    res["large falls by agit"] = summ(big.groupby("agit"))
    res["large falls by year"] = summ(big.groupby("year"))
    res["large falls by coin"] = summ(big.groupby("coin"))
    # grading: regress 48h excess on fall size and evenness for falls
    s = dn[["x48", "rise_z", "even", "top2"]].dropna()
    s = s.assign(fall=-s["rise_z"])
    X = np.column_stack([np.ones(len(s)), (s["fall"]-s["fall"].mean())/s["fall"].std(), (s["even"]-s["even"].mean())/s["even"].std()])
    beta, *_ = np.linalg.lstsq(X, s["x48"].values, rcond=None)
    resid = s["x48"].values - X @ beta
    cov = np.linalg.inv(X.T @ X) * resid.var(ddof=3)
    res["falls: OLS x48 on z(fall), z(evenness)"] = pd.DataFrame({"beta%": beta*100, "t": beta/np.sqrt(np.diag(cov))}, index=["const", "fall", "even"])
    s2 = s.assign(score=((s["fall"]-s["fall"].mean())/s["fall"].std() + (s["even"]-s["even"].mean())/s["even"].std())/2)
    s2["sq"] = pd.qcut(s2["score"], 5, labels=False)
    res["falls: x48 by score (fall+evenness) quintile"] = s2.groupby("sq")["x48"].agg(["count", "mean"]).assign(mean=lambda d: (d["mean"]*100).round(3))
    return res

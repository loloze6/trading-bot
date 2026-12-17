def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values.astype(float)
            n = len(b)
            s_v = pd.Series(v)
            top2 = s_v.rolling(24).apply(lambda x: np.sort(x)[-2:].sum() / x.sum() if x.sum() > 0 else np.nan, raw=True).values
            even = (s_v.rolling(24).median() / s_v.rolling(24).mean()).values
            vol24 = s_v.rolling(24).sum().values
            vol24_rel = vol24 / pd.Series(vol24).rolling(24*30, min_periods=24*10).median().values
            r1 = pd.Series(c).pct_change()
            sd24 = (r1.rolling(24*30, min_periods=24*10).std() * np.sqrt(24)).values
            for i in range(0, n, 48):
                if i < 24: continue
                rise = c[i] / c[i-24] - 1
                d = {"coin": coin, "win": w, "ts": b["timestamp"].iloc[i], "rise": rise,
                     "rise_z": rise / sd24[i] if sd24[i] > 0 else np.nan,
                     "top2": top2[i], "even": even[i], "volrel": vol24_rel[i],
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                     "fc": b["forecast"].iloc[i]}
                for h in (12, 24, 48, 96):
                    d[f"f{h}"] = c[i+h] / c[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    for h in (12, 24, 48, 96):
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
            for h in (12, 24, 48, 96):
                r[f"m{h}%"] = round(sub[f"x{h}"].mean()*100, 3)
                r[f"t{h}"] = round(tcl(sub, f"x{h}"), 2)
            out[str(k)] = r
        return pd.DataFrame(out).T

    df["side"] = np.where(df["rise"] > 0, "up", "down")
    df["conc"] = pd.qcut(df["top2"], 3, labels=["even", "mid", "burst"])
    df["size"] = pd.qcut(df["rise_z"].abs(), 3, labels=["small", "med", "large"])
    df["vq"] = pd.qcut(df["volrel"], 3, labels=["lowvol", "midvol", "highvol"])
    res = {}
    res["side x conc"] = summ(df.groupby(["side", "conc"], observed=True))
    res["side x size (large conc split next)"] = summ(df.groupby(["side", "size"], observed=True))
    big = df[df["size"] == "large"]
    res["large moves: side x conc"] = summ(big.groupby(["side", "conc"], observed=True))
    res["large moves: side x volume level"] = summ(big.groupby(["side", "vq"], observed=True))
    up_even = df[(df["side"] == "up") & (df["top2"] < 0.5)]
    res["up & top2<0.5 by trend"] = summ(up_even.groupby("trend"))
    res["up & top2<0.5 by agit"] = summ(up_even.groupby("agit"))
    res["up & top2<0.5 by coin"] = summ(up_even.groupby("coin"))
    res["up & top2<0.5 by year"] = summ(up_even.groupby("year"))
    res["top2 quantiles"] = df["top2"].describe()
    return res

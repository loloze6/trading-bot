def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (1, 3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sw = r.rolling(30).std() * np.sqrt(14)
            z = (c / c.shift(14) - 1) / sw
            hi = c.rolling(14).max()
            dd = (c / hi - 1) / sw
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b), 5):
                if b.loc[i, "regime_trend"] != "falling" or b.loc[i, "regime_agitation"] != "agitated":
                    continue
                if np.isnan(z.iloc[i]):
                    continue
                d = {"coin": coin, "win": w, "year": ts.iloc[i].year, "z": z.iloc[i], "dd": dd.iloc[i],
                     "fc": b.loc[i, "forecast"]}
                for h in (1, 3, 5, 10):
                    if i + h < len(b):
                        d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]
                    else:
                        d[f"f{h}"] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    df["zq"] = pd.qcut(df["z"], 5, labels=False)
    def summ(g):
        res = {"n": len(g), "z": g["z"].mean()}
        for h in (1, 3, 5, 10):
            x = g[f"f{h}"].dropna()
            res[f"m{h}"] = x.mean()
            res[f"t{h}"] = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        return pd.Series(res)
    out["by_z_quintile"] = df.groupby("zq").apply(summ)
    df["ddq"] = pd.qcut(df["dd"].rank(method="first"), 5, labels=False)
    out["by_dd_quintile"] = df.groupby("ddq").apply(summ)
    reg = {}
    for h in (1, 3, 5, 10):
        for side, s in (("rise", df[df.z > 0]), ("fall", df[df.z < 0]), ("all", df)):
            x = s[["z", f"f{h}"]].dropna()
            lr = stats.linregress(x["z"], x[f"f{h}"])
            reg[f"{side}_h{h}"] = pd.Series({"n": len(x), "slope": lr.slope, "t": lr.slope / lr.stderr})
    out["slopes"] = pd.DataFrame(reg).T
    out["rise_by_coin"] = df[df.z > 0].groupby("coin").apply(summ)
    out["rise_by_year"] = df[df.z > 0].groupby("year").apply(summ)
    out["fall_by_coin"] = df[df.z < 0].groupby("coin").apply(summ)
    out["all_by_year"] = df.groupby("year").apply(summ)
    return out

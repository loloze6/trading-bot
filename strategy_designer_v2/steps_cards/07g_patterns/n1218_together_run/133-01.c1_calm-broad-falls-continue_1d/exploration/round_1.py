def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = 5
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            own3 = c / c.shift(3) - 1
            o3 = O / O.shift(3) - 1
            n_av = o3.notna().sum(axis=1)
            down = (o3 < 0).sum(axis=1) / n_av.replace(0, np.nan)
            om3 = o3.median(axis=1)
            own1 = c / c.shift(1) - 1
            fwd = c.shift(-H) / c - 1
            vol = own1.rolling(30).std()
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b), H):
                if pd.isna(fwd.iloc[i]):
                    continue
                rows.append(dict(coin=coin, w=w, own3=own3.iloc[i], down=down.iloc[i], om3=om3.iloc[i],
                                 own1=own1.iloc[i], fwd=fwd.iloc[i], vol=vol.iloc[i],
                                 trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 wd=ts.iloc[i].weekday(), year=ts.iloc[i].year,
                                 day=ts.iloc[i].normalize()))
    d = pd.DataFrame(rows).dropna(subset=["own3", "down", "fwd"])
    d["drift"] = d.groupby("coin")["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d["sd"] = d.groupby("coin")["fwd"].transform("std")
    # agreement: share of others moving the coin's own way
    d["agree"] = np.where(d["own3"] < 0, d["down"], 1 - d["down"])
    d["sgn"] = np.sign(d["own3"])
    d["cont"] = d["ex"] * d["sgn"]  # continuation in the direction of own 3d move
    d["ab"] = pd.cut(d["agree"], [-0.01, 0.34, 0.5, 0.67, 0.84, 1.0])
    d["rel"] = d["own3"] - d["om3"]  # own idiosyncratic 3d move
    def tday(s, sub):
        g = sub.assign(v=s).groupby("day")["v"].sum()
        m = s.mean(); n = len(g)
        se = np.sqrt(((sub.assign(v=s - m).groupby("day")["v"].sum()) ** 2).sum()) / len(s)
        return m, m / se if se > 0 else np.nan, n
    out = {}
    def tab(key, df, col="cont"):
        r = []
        for k, g in df.groupby(key, observed=True):
            m, t, n = tday(g[col], g)
            r.append(dict(grp=str(k), mean=m, t=t, days=n, cases=len(g)))
        return pd.DataFrame(r)
    out["cont by agreement"] = tab("ab", d)
    d["dir"] = np.where(d["own3"] < 0, "down", "up")
    out["cont by agreement x dir"] = tab(["dir", "ab"], d)
    out["cont by agreement x agitation"] = tab(["ag", "ab"], d)
    out["cont by agreement x trend"] = tab(["trend", "ab"], d)
    # idiosyncratic part: sign of rel vs forward excess over others? use forward ex in sign of rel
    d["relq"] = pd.qcut(d["rel"], 5)
    out["ex by own-minus-others 3d quintile"] = tab("relq", d, "ex")
    d["omq"] = pd.qcut(d["om3"], 5)
    out["ex by others median 3d quintile"] = tab("omq", d, "ex")
    out["ex by own 3d quintile x agitation"] = tab(["ag", pd.qcut(d["own3"], 5)], d, "ex")
    out["ex by weekday"] = tab("wd", d, "ex")
    out["ex by regime"] = tab(["trend", "ag"], d, "ex")
    d["volq"] = d.groupby("coin")["vol"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["ex by vol tercile"] = tab("volq", d, "ex")
    out["n"] = len(d)
    return out

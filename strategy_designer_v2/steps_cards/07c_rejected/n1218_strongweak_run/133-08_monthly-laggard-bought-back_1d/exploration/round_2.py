def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lc = np.log(c)
            others = [k for k in range(1, 12) if f"other_close_{k}" in df.columns]
            g = {}
            for L in (7, 14, 30, 60):
                own = lc - lc.shift(L)
                oth = pd.concat([np.log(df[f"other_close_{k}"].astype(float)).diff(L) for k in others], axis=1).mean(axis=1, skipna=True)
                g[L] = own - oth
            vol = lc.diff().rolling(30, min_periods=20).std() * np.sqrt(30)
            for h in (7, 14, 30):
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(df), h):
                    if np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, h=h, day=pd.Timestamp(df["timestamp"].iloc[i]).floor("D"),
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year, fwd=fwd.iloc[i],
                                     g7=g[7].iloc[i], g14=g[14].iloc[i], g30=g[30].iloc[i], g60=g[60].iloc[i],
                                     vol=vol.iloc[i], agit=df["regime_agitation"].iloc[i], trend=df["regime_trend"].iloc[i]))
    R = pd.DataFrame(rows)
    R["ex"] = R["fwd"] - R.groupby(["coin", "h"])["fwd"].transform("mean")
    def tday(s, d):
        gg = s.groupby(d).sum()
        return gg.mean() / (gg.std(ddof=1) / np.sqrt(len(gg))) if len(gg) > 2 else np.nan
    out = {}
    res = []
    for h in (7, 14, 30):
        for L in ("g7", "g14", "g30", "g60"):
            s = R[R.h == h].dropna(subset=[L]).copy()
            sd = s[L].std()
            for side, m in (("laggard", s[L] < 0), ("leader", s[L] > 0)):
                x = s[m]
                p = (-x[L] / sd) * x["ex"]  # positive = reversal
                res.append(dict(h=h, L=L, side=side, n=len(x), days=x["day"].nunique(), mean=p.mean(), t=tday(p, x["day"]),
                                ex_mean=x["ex"].mean()))
    out["reversal product by side (pos=reversal)"] = pd.DataFrame(res)
    # gap scaled by own 30d vol, laggards, by agitation, h7/h14
    res = []
    for h in (7, 14, 30):
        s = R[(R.h == h)].dropna(subset=["g30", "vol"]).copy()
        s["z"] = s["g30"] / s["vol"]
        lag = s[s.z < 0]
        for a in ("agitated", "calm", "unknown"):
            x = lag[lag.agit == a]
            p = -x["z"] * x["ex"]
            res.append(dict(h=h, agit=a, n=len(x), mean=p.mean(), t=tday(p, x["day"]), ex=x["ex"].mean()))
        p = -lag["z"] * lag["ex"]
        res.append(dict(h=h, agit="all", n=len(lag), mean=p.mean(), t=tday(p, lag["day"]), ex=lag["ex"].mean()))
    out["laggards: volscaled gap x ex by agitation"] = pd.DataFrame(res)
    s = R[R.h == 14].dropna(subset=["g30"]).copy()
    s["q"] = pd.qcut(s["g30"], 5, labels=False)
    out["h14 g30 quintile ex by agitation"] = s.pivot_table(index="q", columns="agit", values="ex", aggfunc="mean")
    s7 = R[R.h == 7].dropna(subset=["g30"]).copy()
    s7["q"] = pd.qcut(s7["g30"], 5, labels=False)
    out["h7 g30 quintile ex by agitation"] = s7.pivot_table(index="q", columns="agit", values="ex", aggfunc="mean")
    out["h7 g30 quintile counts by agitation"] = s7.pivot_table(index="q", columns="agit", values="ex", aggfunc="size")
    # laggard by year at h14
    lag = s[s.g30 < 0].copy(); lag["p"] = -lag["g30"] / s["g30"].std() * lag["ex"]
    out["h14 laggard by year"] = lag.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), mean=x["p"].mean(), t=tday(x["p"], x["day"]))))
    return out

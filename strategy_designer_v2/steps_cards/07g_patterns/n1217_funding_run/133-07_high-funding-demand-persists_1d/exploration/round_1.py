def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            c = b["close"].values
            fr = b["funding_rate"].values.astype(float) if "funding_rate" in b else np.full(n, np.nan)
            frs = pd.Series(fr)
            fr_z = (frs - frs.rolling(90, min_periods=30).mean()) / frs.rolling(90, min_periods=30).std()
            r1 = pd.Series(c).pct_change().values
            vol30 = pd.Series(r1).rolling(30, min_periods=15).std().values
            for t in range(0, n - 7, 7):
                rows.append(dict(coin=coin, w=w, t=t,
                    day=str(b["timestamp"].iloc[t])[:10],
                    fwd7=c[t+7]/c[t]-1,
                    back7=(c[t]/c[t-7]-1) if t >= 7 else np.nan,
                    back1=r1[t] if t >= 1 else np.nan,
                    fc=b["forecast"].iloc[t], fr=fr[t], frz=fr_z.iloc[t],
                    vol=vol30[t],
                    trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                    wd=pd.Timestamp(b["timestamp"].iloc[t]).weekday()))
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd7"] - df.groupby("coin")["fwd7"].transform("mean")
    df["back7z"] = df["back7"] / (df["vol"] * np.sqrt(7))
    out = {}
    def tab(col, q=5):
        d = df.dropna(subset=[col, "ex"]).copy()
        d["bin"] = d.groupby("coin")[col].transform(lambda s: pd.qcut(s.rank(method="first"), q, labels=False))
        g = d.groupby("bin")["ex"]
        return pd.DataFrame({"n": g.size(), "mean_ex_%": g.mean()*100,
                             "t": g.mean()/(g.std()/np.sqrt(g.size())),
                             f"{col}_mean": d.groupby("bin")[col].mean()})
    out["forecast quintile"] = tab("fc")
    out["raw funding level quintile"] = tab("fr")
    out["funding z (90d) quintile"] = tab("frz")
    out["past 7d return z quintile"] = tab("back7z")
    out["past 1d return quintile"] = tab("back1")
    out["vol30 quintile"] = tab("vol")
    d = df.copy(); d["reg"] = d["trend"] + " " + d["agit"]
    g = d.groupby("reg")["ex"]
    out["by regime"] = pd.DataFrame({"n": g.size(), "mean_ex_%": g.mean()*100, "t": g.mean()/(g.std()/np.sqrt(g.size()))})
    # forecast slope within regime
    res = {}
    for reg, s in d.dropna(subset=["fc"]).groupby("reg"):
        if len(s) > 40 and s["fc"].std() > 0:
            lr = stats.linregress(s["fc"], s["ex"]); res[reg] = (len(s), lr.slope*100, lr.slope/lr.stderr)
    out["fc slope by regime (n, slope%, t)"] = pd.DataFrame(res, index=["n","slope_%","t"]).T
    res = {}
    for reg, s in d.dropna(subset=["back7z"]).groupby("reg"):
        if len(s) > 40:
            lr = stats.linregress(s["back7z"], s["ex"]); res[reg] = (len(s), lr.slope*100, lr.slope/lr.stderr)
    out["past7z slope by regime"] = pd.DataFrame(res, index=["n","slope_%","t"]).T
    res = {}
    for reg, s in d.dropna(subset=["fr"]).groupby("reg"):
        if len(s) > 40 and s["fr"].std() > 0:
            z = s.groupby("coin")["fr"].transform(lambda x: (x - x.mean())/x.std())
            ok = z.notna()
            lr = stats.linregress(z[ok], s["ex"][ok]); res[reg] = (ok.sum(), lr.slope*100, lr.slope/lr.stderr)
    out["raw funding (coin z) slope by regime"] = pd.DataFrame(res, index=["n","slope_%","t"]).T
    g = df.groupby("w")["ex"]
    lrw = {w: stats.linregress(s.dropna(subset=["fc"])["fc"], s.dropna(subset=["fc"])["ex"]) for w, s in df.groupby("w") if s["fc"].notna().sum() > 20}
    out["fc slope by window"] = pd.DataFrame({w: (l.slope*100, l.slope/l.stderr) for w, l in lrw.items()}, index=["slope_%","t"]).T
    # book daily by weekday
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["wd"] = pd.to_datetime(x["day"]).dt.weekday; x["coin"] = coin; dd.append(x)
    dd = pd.concat(dd)
    g = dd.groupby("wd")[["book_return", "coin_return"]]
    out["daily by weekday (mean %)"] = g.mean()*100
    out["n grid"] = len(df)
    return out

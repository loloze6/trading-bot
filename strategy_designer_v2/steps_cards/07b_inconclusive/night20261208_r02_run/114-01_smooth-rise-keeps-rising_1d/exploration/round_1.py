def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = 14
    rows = []
    for coin, wins in bars.items():
        # coin mean H-bar return over all windows (non-overlapping grid)
        per = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            per.extend(list(c[idx + H] / c[idx] - 1))
        mu = np.mean(per) if per else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            dif = np.abs(np.diff(c, prepend=np.nan))
            for h2 in [7, 14, 28]:
                pass
            r28 = pd.Series(c).pct_change(28).values
            er = (pd.Series(c).diff(28).abs() / pd.Series(dif).rolling(28).sum()).values
            for i in range(0, n - H, H):
                d = dict(coin=coin, w=w, day=str(b["timestamp"].iloc[i])[:10],
                         f=b["forecast"].iloc[i], ex=c[i + H] / c[i] - 1 - mu,
                         r28=r28[i], er=er[i],
                         trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                         year=str(b["timestamp"].iloc[i])[:4])
                for h2 in [3, 7, 21, 28]:
                    d["ret%d" % h2] = c[i + h2] / c[i] - 1 if i + h2 < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)

    def cl(sub, x="f", y="ex"):
        s = sub.dropna(subset=[x, y])
        if len(s) < 20:
            return pd.Series(dict(n=len(s), slope=np.nan, t=np.nan))
        X = s[x].values - s[x].mean(); Y = s[y].values - s[y].mean()
        b = (X * Y).sum() / (X * X).sum()
        e = Y - b * X
        g = pd.Series(X * e).groupby(s["day"].values).sum()
        G = len(g)
        v = (g ** 2).sum() / (X * X).sum() ** 2 * G / (G - 1)
        return pd.Series(dict(n=len(s), days=G, slope=b, t=b / np.sqrt(v), meanex=s[y].mean()))

    out = {}
    out["all"] = cl(df).to_frame().T
    out["by_side"] = pd.DataFrame({"long f>0": cl(df[df.f > 0]), "short f<0": cl(df[df.f < 0])}).T
    df["q"] = pd.qcut(df.f.rank(method="first"), 5, labels=False)
    out["mean_excess_by_forecast_quintile"] = df.groupby("q").agg(n=("ex", "size"), f=("f", "mean"), ex=("ex", "mean"), sd=("ex", "std"))
    out["by_trend"] = df.groupby("trend").apply(cl)
    out["by_agit"] = df.groupby("agit").apply(cl)
    out["by_regime"] = df.groupby(["trend", "agit"]).apply(cl)
    out["by_coin"] = df.groupby("coin").apply(cl)
    out["by_year"] = df.groupby("year").apply(cl)
    # other horizons (raw returns, slope on forecast)
    hz = {}
    for h2 in [3, 7, 21, 28]:
        hz["h%d" % h2] = cl(df, "f", "ret%d" % h2)
    out["other_horizons_raw"] = pd.DataFrame(hz).T
    # smooth vs jumpy: given r28, does er add?
    s = df.dropna(subset=["r28", "er"]).copy()
    s["sr"] = np.sign(s.r28)
    s["dir_ex"] = s.ex * s.sr
    s["erq"] = pd.qcut(s.er, 3, labels=["jumpy", "mid", "smooth"])
    s["absr"] = pd.qcut(s.r28.abs(), 3, labels=["small", "mid", "large"])
    out["dir_excess_by_er_x_size"] = s.pivot_table(index="erq", columns="absr", values="dir_ex", aggfunc="mean")
    out["dir_excess_by_er_x_side"] = s.pivot_table(index="erq", columns="sr", values="dir_ex", aggfunc="mean")
    out["slope_on_r28_only"] = cl(s, "r28", "ex").to_frame().T
    s["rer"] = s.r28 * s.er
    out["slope_on_r28xer"] = cl(s, "rer", "ex").to_frame().T
    return out

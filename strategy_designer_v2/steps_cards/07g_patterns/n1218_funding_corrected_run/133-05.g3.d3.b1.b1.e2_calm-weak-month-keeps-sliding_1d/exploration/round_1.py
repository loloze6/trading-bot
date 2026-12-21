def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    daily = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd20 = r.rolling(20).std()
            ret20 = c / c.shift(20) - 1
            sc = ret20 / (sd20 * np.sqrt(20))
            ret5 = c / c.shift(5) - 1
            sc5 = ret5 / (sd20 * np.sqrt(5))
            vol_rank = sd20 / r.rolling(120, min_periods=60).std()
            f10 = c.shift(-10) / c - 1
            f3 = c.shift(-3) / c - 1
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n, 10):
                rows.append(dict(coin=coin, w=w, sc=sc.iloc[i], sc5=sc5.iloc[i], vr=vol_rank.iloc[i],
                                 f10=f10.iloc[i], trend=b["regime_trend"].iloc[i],
                                 agit=b["regime_agitation"].iloc[i], fc=b["forecast"].iloc[i],
                                 year=ts.iloc[i].year))
            for i in range(0, n, 3):
                daily.append(dict(coin=coin, w=w, sc5=sc5.iloc[i], f3=f3.iloc[i], d1=r.iloc[i]/sd20.iloc[i] if sd20.iloc[i] else np.nan,
                                  trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    g = pd.DataFrame(rows).dropna(subset=["f10", "sc"])
    g["ex"] = g["f10"] - g.groupby("coin")["f10"].transform("mean")
    d = pd.DataFrame(daily).dropna(subset=["f3", "sc5"])
    d["ex"] = d["f3"] - d.groupby("coin")["f3"].transform("mean")
    out = {}
    def tab(df, col, key, q=5):
        df = df.copy()
        df["q"] = pd.qcut(df[col], q, labels=False, duplicates="drop")
        t = df.groupby("q")[key].agg(["mean", "count", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        return t.round(4)
    out["sc20 quint all, ex10"] = tab(g, "sc", "ex")
    out["sc20 quint calm"] = tab(g[g.agit == "calm"], "sc", "ex")
    out["sc20 quint agitated"] = tab(g[g.agit == "agitated"], "sc", "ex")
    out["regime ex10"] = g.groupby(["trend", "agit"])["ex"].agg(["mean", "count"]).round(4)
    out["volrank quint ex10"] = tab(g.dropna(subset=["vr"]), "vr", "ex")
    def slope(df, x, y):
        df = df.dropna(subset=[x, y])
        s = stats.linregress(df[x], df[y])
        return f"slope {s.slope:.4f} t {s.slope/s.stderr:.2f} n {len(df)}"
    for tr in ["rising", "falling", "choppy"]:
        out[f"sc20 slope {tr}"] = slope(g[g.trend == tr], "sc", "ex")
        out[f"sc20 slope {tr} calm"] = slope(g[(g.trend == tr) & (g.agit == "calm")], "sc", "ex")
    out["sc5 quint ex3 all"] = tab(d, "sc5", "ex")
    out["d1 quint ex3 all"] = tab(d.dropna(subset=["d1"]), "d1", "ex")
    out["sc20 slope by year"] = g.groupby("year").apply(lambda x: slope(x, "sc", "ex") if len(x) > 20 else "")
    # weekday
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin
            dd.append(x)
    D = pd.concat(dd)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    wt = D.groupby("wd")["coin_return"].agg(["mean", "count", "std"])
    wt["t"] = wt["mean"] / (wt["std"] / np.sqrt(wt["count"]))
    out["weekday coin ret"] = wt.round(5)
    bt = D.groupby("wd")["book_return"].agg(["mean", "count"])
    out["weekday book ret"] = bt.round(5)
    return out

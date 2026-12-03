def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 7
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            b["ret1"] = r1
            b["s14"] = (c / c.shift(14) - 1) / (sd30 * np.sqrt(14))
            b["s3"] = (c / c.shift(3) - 1) / (sd30 * np.sqrt(3))
            b["s1"] = r1 / sd30
            hi20 = b["high"].rolling(20, min_periods=10).max()
            lo20 = b["low"].rolling(20, min_periods=10).min()
            b["rangepos"] = (c - lo20) / (hi20 - lo20)
            b["vol30"] = sd30
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"])
            b["fwd"] = c.shift(-H) / c - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["daykey"] = pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64")
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    g = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    drift = g.groupby("coin")["fwd"].mean()
    usd = g.groupby("coin")["fwd"].std()
    g["unus"] = g["fwd"] - g["coin"].map(drift)
    g["str"] = g["unus"] / g["coin"].map(usd)
    cc = g[(g["regime_trend"] == "choppy") & (g["regime_agitation"] == "calm")].copy()
    out = {}
    out["n grid all / choppy calm"] = pd.Series({"all": len(g), "cc": len(cc), "cc_mean_unus": cc["unus"].mean(), "cc_mean_fwd": cc["fwd"].mean()})
    def tclust(x):
        s = x.groupby(cc.loc[x.index, "daykey"]).sum() if len(x) else x
        n = len(s)
        if n < 3: return np.nan
        return s.mean() / (s.std(ddof=1) / np.sqrt(n)) * 1  # approx
    def qtab(col, q=5):
        d = cc[[col, "unus", "fwd", "str", "daykey"]].dropna()
        d["q"] = pd.qcut(d[col], q, labels=False, duplicates="drop")
        t = d.groupby("q").agg(lo=(col, "min"), hi=(col, "max"), n=("unus", "size"), unus=("unus", "mean"), fwd=("fwd", "mean"), strength=("str", "mean"))
        t["t"] = d.groupby("q")["unus"].apply(lambda x: x.mean() / (x.std(ddof=1) / np.sqrt(len(x))))
        return t
    for col in ["s14", "s3", "s1", "rangepos", "vol30", "clv"]:
        out["cc by " + col] = qtab(col)
    d = cc.dropna(subset=["unus"])
    out["cc by weekday"] = d.groupby("wd")["unus"].agg(["size", "mean"])
    out["cc by year"] = d.groupby("yr")["unus"].agg(["size", "mean"])
    out["cc by coin"] = d.groupby("coin")["unus"].agg(["size", "mean"])
    out["cc by window"] = d.groupby("win")["unus"].agg(["size", "mean"])
    # previous regime: was trend before choppy rising or falling? use bars in choppy (time since) - proxy: 60-day return
    rows2 = []
    # book days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin; x["win"] = w; dd.append(x)
    D = pd.concat(dd, ignore_index=True)
    bk = D.groupby(["win", "day"])["book_return"].mean().dropna()
    out["book days"] = pd.Series({"n": len(bk), "mean": bk.mean(), "sd": bk.std(), "top10_share_of_sum": bk.nlargest(10).sum() / bk.sum() if bk.sum() != 0 else np.nan, "bot10_sum": bk.nsmallest(10).sum(), "sum": bk.sum()})
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; T.append(t)
    if T:
        T = pd.concat(T, ignore_index=True)
        T["days"] = T["duration_minutes"] / 1440
        T["fq"] = pd.qcut(T["entry_forecast"], 4, labels=False, duplicates="drop")
        out["trades by entry forecast q"] = T.groupby("fq").agg(n=("profit_loss_percent", "size"), f=("entry_forecast", "mean"), pl=("profit_loss_percent", "mean"), net=("net_profit_loss_percent", "mean"), days=("days", "mean"))
    return out

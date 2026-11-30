def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            rr = ((h - l) / c).rolling(30, min_periods=20).mean()
            r1 = c.pct_change()
            r3 = c.pct_change(3)
            r5 = c.pct_change(5)
            sd = r1.rolling(30, min_periods=20).std()
            fa = b["regime"].isin(["mean_reversion", "unknown"]).astype(int)
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for H in (1, 3, 7):
                fwd = c.shift(-H) / c - 1
                for i in range(0, n, H):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, H=H, s1=r1.iloc[i] / rr.iloc[i] if rr.iloc[i] else np.nan,
                                     s3=r3.iloc[i] / (sd.iloc[i] * np.sqrt(3)), s5=r5.iloc[i] / (sd.iloc[i] * np.sqrt(5)),
                                     vol=sd.iloc[i], fa=fa.iloc[i], wd=ts.iloc[i].dayofweek,
                                     yr=ts.iloc[i].year, day=ts.iloc[i].normalize(), fwd=fwd.iloc[i]))
    df = pd.DataFrame(rows)
    # drift per coin and H
    df["dr"] = df.groupby(["coin", "H"])["fwd"].transform("mean")
    df["ab"] = df["fwd"] - df["dr"]
    out["share falling agitated by H"] = df.groupby("H")["fa"].agg(["mean", "count"])

    def tab(sub, col):
        sub = sub.dropna(subset=[col, "ab"])
        if len(sub) < 50:
            return None
        q = pd.qcut(sub[col], 5, labels=False, duplicates="drop")
        g = sub.groupby(q)["ab"]
        t = g.mean() / (g.std() / np.sqrt(g.count()))
        r = pd.DataFrame({"lo": sub.groupby(q)[col].min(), "mean_ab": g.mean(), "t": t, "n": g.count()})
        rho, p = stats.spearmanr(sub[col], sub["ab"])
        r.loc["spearman"] = [np.nan, rho, p, len(sub)]
        return r
    for H in (1, 3, 7):
        for col in ("s1", "s3", "s5"):
            for name, sub in (("all", df[df.H == H]), ("fa", df[(df.H == H) & (df.fa == 1)]), ("notfa", df[(df.H == H) & (df.fa == 0)])):
                r = tab(sub, col)
                if r is not None:
                    out[f"H{H} {col} {name}"] = r
    # weekday, H=1
    d1 = df[df.H == 1]
    g = d1.groupby("wd")["ab"]
    out["weekday H1"] = pd.DataFrame({"mean": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count())), "n": g.count()})
    # vol tercile H3
    d3 = df[df.H == 3].dropna(subset=["vol"])
    d3 = d3.assign(vq=d3.groupby("coin")["vol"].transform(lambda x: pd.qcut(x, 3, labels=False, duplicates="drop")))
    g = d3.groupby(["vq"])["fwd"]
    out["vol tercile H3 raw fwd"] = pd.DataFrame({"mean": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count())), "n": g.count()})
    # book
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t):
                tr.append(t.assign(coin=coin))
    if tr:
        T = pd.concat(tr)
        out["trades by coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean", "median"])
    return out

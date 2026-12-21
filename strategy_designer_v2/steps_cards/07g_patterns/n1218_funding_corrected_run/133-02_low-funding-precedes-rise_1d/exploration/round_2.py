def explore(data):
    import numpy as np, pandas as pd
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            fr = b["funding_rate"].astype(float)
            b["fwd"] = c.shift(-H) / c - 1
            m90 = fr.shift(1).rolling(90, min_periods=30).mean()
            s90 = fr.shift(1).rolling(90, min_periods=30).std()
            b["fr_z"] = (fr - m90) / s90
            b["fr_dev"] = (fr - m90) * 1e4
            b["past5"] = c / c.shift(H) - 1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"] = coin; b["win"] = w
            rows.append(b.iloc[::H].copy())
    d = pd.concat(rows).dropna(subset=["fwd"])
    d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
    out = {}
    def dayt(s, col):
        s = s.dropna(subset=[col, "ex"]).copy()
        x = s[col] - s[col].mean()
        beta = (x * s["ex"]).sum() / (x ** 2).sum()
        res = s["ex"] - s["ex"].mean() - beta * x
        g = (x * res).groupby(s["day"]).sum()
        se = np.sqrt((g ** 2).sum() * len(g) / (len(g) - 1)) / (x ** 2).sum()
        return beta, beta / se, len(s), s["day"].nunique()
    def meant(v, days):
        g = v.groupby(days).sum()
        n = len(v)
        return v.mean(), (g.sum() / n) / (np.sqrt((g ** 2).sum() * len(g) / (len(g) - 1)) / n), n, len(g)
    r = {}
    pos = d[d["fr_z"] > 0]
    r["slope fr_z, all"] = dayt(d, "fr_z")
    r["slope fr_z, fr_z>0"] = dayt(pos, "fr_z")
    r["slope fr_z, fr_z<=0"] = dayt(d[d["fr_z"] <= 0], "fr_z")
    r["slope fr_dev, fr_z>0"] = dayt(pos, "fr_dev")
    out["slopes (beta, t_day, n, days)"] = pd.DataFrame(r, index=["beta", "t", "n", "days"]).T
    top = d[d["fr_z"] > d["fr_z"].quantile(0.8)]
    out["top fr_z quintile by window"] = top.groupby("win")["ex"].agg(["size", "mean"])
    out["top fr_z quintile by trend"] = top.groupby("regime_trend")["ex"].agg(["size", "mean"])
    out["top fr_z quintile, day t"] = pd.Series(meant(top["ex"], top["day"]), index=["mean", "t", "n", "days"])
    out["top fr_z quintile by past5 sign"] = top.groupby(np.sign(top["past5"]))["ex"].agg(["size", "mean"])
    fri = d[d["wd"] == 4]
    out["friday day t"] = pd.Series(meant(fri["ex"], fri["day"]), index=["mean", "t", "n", "days"])
    out["friday by window"] = fri.groupby("win")["ex"].agg(["size", "mean"])
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            fr = b["funding_rate"].astype(float) if "funding_rate" in b else pd.Series(np.nan, index=b.index)
            b["fwd"] = c.shift(-H) / c - 1
            b["past5"] = c / c.shift(H) - 1
            b["past20"] = c / c.shift(20) - 1
            r1 = c.pct_change()
            b["vol20"] = r1.rolling(20).std()
            b["fr"] = fr
            b["fr_mean90"] = fr.shift(1).rolling(90, min_periods=30).mean()
            b["fr_std90"] = fr.shift(1).rolling(90, min_periods=30).std()
            b["fr_z"] = (fr - b["fr_mean90"]) / b["fr_std90"]
            b["fr3"] = fr.rolling(3).mean()
            b["fr_chg5"] = fr - fr.shift(5)
            b["fc"] = b["debug_info.components.funding_shortfall.post_pipeline_value"]
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"] = coin; b["win"] = w
            g = b.iloc[::H].copy()
            rows.append(g)
    d = pd.concat(rows)
    d = d.dropna(subset=["fwd"])
    d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
    d["volrel"] = d["vol20"] / d.groupby("coin")["vol20"].transform("median")
    out = {}
    def tclust(x, y):
        m = x.notna() & y.notna()
        x, y, dd = x[m], y[m], d.loc[m.index[m], "day"] if False else None
        return None
    def grp(col, q=5):
        s = d.dropna(subset=[col, "ex"]).copy()
        s["q"] = pd.qcut(s[col].rank(method="first"), q, labels=False)
        r = s.groupby("q").agg(n=("ex", "size"), mean_ex=("ex", "mean"), xmean=(col, "mean"))
        r["t"] = s.groupby("q")["ex"].apply(lambda v: v.mean() / (v.std() / np.sqrt(len(v))))
        return r
    def daytr(col):
        s = d.dropna(subset=[col, "ex"]).copy()
        s["z"] = (s[col] - s[col].mean()) / s[col].std()
        s["p"] = s["z"] * s["ex"]
        p = s.groupby("day")["p"].sum()
        return float(p.sum() / (p.std() * np.sqrt(len(p)))) if len(p) > 2 else np.nan
    for col in ["fr", "fr_z", "fr3", "fr_chg5", "past5", "past20", "volrel", "fc"]:
        out["q_" + col] = grp(col)
    out["day-clustered t of ex on (z-scored) feature"] = pd.Series({c: daytr(c) for c in ["fr", "fr_z", "fr3", "fr_chg5", "past5", "past20", "volrel", "fc"]})
    s = d.dropna(subset=["fr_z", "ex"])
    out["fr_z quint by trend"] = s.assign(q=pd.qcut(s["fr_z"].rank(method="first"), 3, labels=False)).groupby(["regime_trend", "q"])["ex"].agg(["size", "mean"])
    out["ex by regime"] = d.groupby(["regime_trend", "regime_agitation"])["ex"].agg(["size", "mean", "std"])
    out["ex by weekday (start)"] = d.groupby("wd")["ex"].agg(["size", "mean"])
    out["ex by window"] = d.groupby("win")["ex"].agg(["size", "mean"])
    out["fr raw sign"] = d.groupby(np.sign(d["fr"]))["ex"].agg(["size", "mean"])
    # book: daily returns, largest gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; t["win"] = w; dd.append(t)
    D = pd.concat(dd)
    bk = D.groupby(["win", "day"])[["book_return", "coin_return"]].mean().dropna()
    out["book vs hold by window"] = bk.groupby(level=0).agg(["mean", "count"])
    out["book corr hold"] = float(bk["book_return"].corr(bk["coin_return"]))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            mad30 = r1.abs().rolling(30).mean()
            rng5 = (c.shift(1).rolling(5).max() - c.shift(1).rolling(5).min()) / c.shift(1)
            width = rng5 / mad30
            ret5 = c / c.shift(5) - 1
            ret20 = c / c.shift(20) - 1
            vol30 = r1.rolling(30).std()
            fall = (b["regime_trend"] == "falling").astype(int)
            # age of falling state: consecutive falling days
            grp = (fall != fall.shift()).cumsum()
            age = fall.groupby(grp).cumsum()
            fwd = c.shift(-H) / c - 1
            for i in range(0, len(b), H):
                if pd.isna(fwd.iloc[i]):
                    continue
                rows.append(dict(coin=coin, w=w, trend=b["regime_trend"].iloc[i],
                                 agit=b["regime_agitation"].iloc[i],
                                 fwd=fwd.iloc[i], width=width.iloc[i], ret5=ret5.iloc[i] / (vol30.iloc[i] * np.sqrt(5)) if vol30.iloc[i] > 0 else np.nan,
                                 ret20=ret20.iloc[i] / (vol30.iloc[i] * np.sqrt(20)) if vol30.iloc[i] > 0 else np.nan,
                                 age=age.iloc[i], fc=b["forecast"].iloc[i],
                                 pos=b["postRebalance_current_allocation"].iloc[i],
                                 wd=pd.Timestamp(b["timestamp"].iloc[i]).dayofweek))
    g = pd.DataFrame(rows)
    g["drift"] = g.groupby("coin")["fwd"].transform("mean")
    g["ex"] = g["fwd"] - g["drift"]
    g["reg"] = g["trend"] + " " + g["agit"]
    out = {}
    def summ(df, key):
        s = df.groupby(key)["ex"].agg(["count", "mean", "std"])
        s["t"] = s["mean"] / (s["std"] / np.sqrt(s["count"]))
        s["fwd_mean"] = df.groupby(key)["fwd"].mean()
        return s.round(4)
    out["by regime"] = summ(g, "reg")
    fc = g[g["reg"] == "falling calm"].copy()
    fc["age_b"] = pd.cut(fc["age"], [0, 40, 80, 150, 10000])
    out["falling calm by age"] = summ(fc, "age_b")
    fa = g[g["trend"] == "falling"].copy()
    fa["age_b"] = pd.cut(fa["age"], [0, 40, 80, 150, 10000])
    out["falling (any agit) by age"] = summ(fa, "age_b")
    for col in ["width", "ret5", "ret20"]:
        d = fc.dropna(subset=[col]).copy()
        d["q"] = pd.qcut(d[col], 3, labels=["lo", "mid", "hi"])
        out[f"falling calm by {col} tercile"] = summ(d, "q")
    # all regimes, ret20 and width terciles
    for col in ["ret20", "width"]:
        d = g.dropna(subset=[col]).copy()
        d["q"] = pd.qcut(d[col], 3, labels=["lo", "mid", "hi"])
        out[f"all regimes {col} x regime"] = d.groupby(["reg", "q"])["ex"].agg(["count", "mean"]).round(4)
    # correlations within each regime
    cr = {}
    for reg, d in g.groupby("reg"):
        for col in ["width", "ret5", "ret20"]:
            dd = d.dropna(subset=[col])
            if len(dd) > 30:
                rr, p = stats.spearmanr(dd[col], dd["ex"])
                cr[(reg, col)] = (len(dd), round(rr, 3), round(p, 4))
    out["spearman by regime"] = pd.DataFrame(cr, index=["n", "rho", "p"]).T
    # book daily returns by weekday, regime days
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["w"] = w
            dl.append(d)
    D = pd.concat(dl)
    D["wd"] = pd.to_datetime(D["day"]).dt.dayofweek
    s = D.groupby("wd")[["book_return", "coin_return"]].agg(["mean", "count"])
    out["days by weekday"] = s
    # coin daily return by weekday, t
    t = D.dropna(subset=["coin_return"]).groupby("wd")["coin_return"].agg(["mean", "std", "count"])
    t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
    out["coin ret weekday t"] = t.round(5)
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            hi = c.rolling(30, min_periods=20).max()
            depth = c / hi - 1
            # standardised depth over 60 values (like the plan)
            z = (depth - depth.rolling(60, min_periods=20).mean()) / depth.rolling(60, min_periods=20).std()
            ret7 = c / c.shift(7) - 1
            for h in (3, 5, 10, 20):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                sub = pd.DataFrame({
                    "coin": coin, "win": w, "h": h,
                    "depth": depth.iloc[idx].values, "z": z.iloc[idx].values,
                    "ret7": ret7.iloc[idx].values,
                    "fwd": fwd.iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values,
                    "year": pd.to_datetime(b["timestamp"].iloc[idx]).dt.year.values,
                    "day": pd.to_datetime(b["timestamp"].iloc[idx]).dt.floor("D").values,
                })
                rows.append(sub)
    df = pd.concat(rows).dropna(subset=["fwd", "depth"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    out = {}

    def tday(s):
        g = s.groupby(level=0).sum() if False else s
        return g

    def summarize(d):
        g = d.groupby("day")["ex"].sum()
        n = len(d)
        t = g.mean() / (g.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan
        return pd.Series({"n": n, "days": len(g), "mean_ex": d["ex"].mean(), "mean_fwd": d["fwd"].mean(), "t_ex": t})

    res = []
    for h in (3, 5, 10, 20):
        for tr in ("choppy", "falling", "rising"):
            d = df[(df.h == h) & (df.trend == tr)].copy()
            if len(d) < 20:
                continue
            d["q"] = pd.qcut(d["depth"].rank(method="first"), 5, labels=["q1deep", "q2", "q3", "q4", "q5near"])
            for q, dd in d.groupby("q", observed=True):
                s = summarize(dd); s["h"] = h; s["trend"] = tr; s["q"] = q
                res.append(s)
    out["by_h_trend_depthquintile"] = pd.DataFrame(res).set_index(["h", "trend", "q"]).round(4)

    d = df[(df.h == 10) & (df.trend == "choppy")].copy()
    d["deep"] = d["depth"] <= d["depth"].quantile(0.2)
    r = []
    for key, dd in d.groupby(["deep", "agit"]):
        s = summarize(dd); s["key"] = str(key); r.append(s)
    out["choppy10_deep_by_agitation"] = pd.DataFrame(r).set_index("key").round(4)
    r = []
    for key, dd in d.groupby(["deep", "coin"]):
        s = summarize(dd); s["key"] = str(key); r.append(s)
    out["choppy10_deep_by_coin"] = pd.DataFrame(r).set_index("key").round(4)
    r = []
    for key, dd in d[d.deep].groupby("year"):
        s = summarize(dd); s["key"] = key; r.append(s)
    out["choppy10_deep_by_year"] = pd.DataFrame(r).set_index("key").round(4)
    # depth and above/below 200d mean? use previous trend proxy: ret7 within deep
    dd = d[d.deep].copy()
    dd["r7q"] = pd.qcut(dd["ret7"].rank(method="first"), 3, labels=["r7_low", "r7_mid", "r7_high"])
    r = []
    for key, x in dd.groupby("r7q", observed=True):
        s = summarize(x); s["key"] = key; r.append(s)
    out["choppy10_deep_by_7dret"] = pd.DataFrame(r).set_index("key").round(4)
    # spearman correlation depth vs ex per h, choppy
    r = []
    for h in (3, 5, 10, 20):
        for tr in ("choppy", "falling", "rising"):
            x = df[(df.h == h) & (df.trend == tr)]
            rho, p = stats.spearmanr(x["depth"], x["ex"])
            r.append({"h": h, "trend": tr, "n": len(x), "rho": rho, "p": p})
    out["spearman_depth_ex"] = pd.DataFrame(r).round(4)
    # book: per trade side summary
    tr = pd.concat([t for wins in data["trades"].values() for t in wins.values()])
    out["trades"] = pd.Series({"n": len(tr), "mean_pl": tr["profit_loss_percent"].mean(),
                               "mean_net": tr["net_profit_loss_percent"].mean(),
                               "win_share": (tr["profit_loss_percent"] > 0).mean()})
    return out

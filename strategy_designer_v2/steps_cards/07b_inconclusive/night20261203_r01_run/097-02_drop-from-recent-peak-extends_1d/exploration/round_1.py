def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    H = [3, 5, 10, 15]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            hi = b["high"].astype(float); lo = b["low"].astype(float)
            peak = c.shift(1).rolling(5).max()
            rng = (hi - lo).rolling(20).mean()
            drop = (peak - c).clip(lower=0) / rng
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            for h in H:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(b), h):
                    if i + h >= len(b) or not np.isfinite(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, day=str(b["timestamp"].iloc[i])[:10],
                                     year=str(b["timestamp"].iloc[i])[:4], reg=bool(reg.iloc[i]),
                                     drop=drop.iloc[i], fc=b["forecast"].iloc[i], fwd=fwd.iloc[i]))
    df = pd.DataFrame(rows)
    # coin drift per horizon over all windows
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    df["short_ex"] = -df["ex"]
    df["short_tot"] = -df["fwd"]
    r = df[df.reg & (df["drop"] > 0) & df["drop"].notna()].copy()
    def tday(s, days):
        g = (s - s.mean()).groupby(days).sum()
        se = np.sqrt((g ** 2).sum()) / len(s)
        return s.mean() / se if se > 0 else np.nan
    res = []
    for h in H:
        x = r[r.h == h]
        res.append(dict(h=h, n=len(x), days=x.day.nunique(), short_ex=x.short_ex.mean(),
                        t=tday(x.short_ex, x.day), short_tot=x.short_tot.mean(),
                        t_tot=tday(x.short_tot, x.day),
                        corr_drop_shortex=stats.spearmanr(x["drop"], x.short_ex)[0]))
    out["by horizon, regime, drop>0"] = pd.DataFrame(res)
    # no-drop regime cases for comparison
    res = []
    for h in H:
        x = df[df.reg & (df.h == h)]
        x0 = x[x["drop"] == 0]
        res.append(dict(h=h, n_nodrop=len(x0), short_ex_nodrop=x0.short_ex.mean(),
                        n_all=len(x), short_ex_all=x.short_ex.mean()))
    out["regime cases without drop"] = pd.DataFrame(res)
    x = r[r.h == 10].copy()
    x["q"] = pd.qcut(x["drop"], 4, labels=["q1", "q2", "q3", "q4"])
    out["h10 by drop quartile"] = x.groupby("q").agg(n=("short_ex", "size"), drop=("drop", "mean"),
                                                      short_ex=("short_ex", "mean"), short_tot=("short_tot", "mean"))
    out["h10 by coin"] = x.groupby("coin").agg(n=("short_ex", "size"), short_ex=("short_ex", "mean"),
                                                short_tot=("short_tot", "mean"), drift=("drift", "mean"))
    out["h10 by year"] = x.groupby("year").agg(n=("short_ex", "size"), short_ex=("short_ex", "mean"),
                                                short_tot=("short_tot", "mean"))
    y = r[r.h == 5].copy()
    y["q"] = pd.qcut(y["drop"], 4, labels=["q1", "q2", "q3", "q4"])
    out["h5 by drop quartile"] = y.groupby("q").agg(n=("short_ex", "size"), drop=("drop", "mean"),
                                                     short_ex=("short_ex", "mean"), short_tot=("short_tot", "mean"))
    out["h5 by coin"] = y.groupby("coin").agg(n=("short_ex", "size"), short_ex=("short_ex", "mean"),
                                               short_tot=("short_tot", "mean"))
    return out

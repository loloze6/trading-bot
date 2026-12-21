def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            ret20 = c / c.shift(20) - 1
            sd20 = r1.rolling(20).std()
            sr = ret20 / (sd20 * np.sqrt(20))
            n = len(b)
            for h in (5, 10, 20, 40):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if pd.isna(fwd.iloc[i]) or pd.isna(sr.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i,
                                     day=b["timestamp"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     ag=b["regime_agitation"].iloc[i], tr=b["regime_trend"].iloc[i],
                                     sr=sr.iloc[i], fwd=fwd.iloc[i], fc=b["forecast"].iloc[i]))
    d = pd.DataFrame(rows)
    # coin drift per horizon (all bars)
    drift = d.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(drift, on=["coin", "h"])
    d["ex"] = d["fwd"] - d["drift"]
    d["dirx"] = np.sign(d["sr"]) * d["ex"]
    def summ(g):
        def tday(x):
            s = x.groupby(x.index.map(lambda k: g.loc[k, "day"])).sum() if False else None
        s = g.groupby("day")["dirx"].sum()
        n = len(g); D = len(s)
        m = g["dirx"].mean()
        se = np.sqrt((s - s.mean()*0).pow(2).sum()) / n if n > 0 else np.nan
        # clustered: deviations summed per day
        dev = (g["dirx"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev**2).sum() * D / max(D - 1, 1)) / n
        rho = stats.spearmanr(g["sr"], g["ex"])[0] if n > 5 else np.nan
        return pd.Series(dict(n=n, days=D, mean_dir_ex=m, t=m / se if se > 0 else np.nan, spearman=rho))
    out = {}
    calm = d[d.ag == "calm"]
    out["calm by horizon"] = calm.groupby("h").apply(summ)
    out["agitated by horizon"] = d[d.ag == "agitated"].groupby("h").apply(summ)
    c20 = calm[calm.h == 20].copy()
    c20["side"] = np.where(c20.sr > 0, "up", "down")
    out["calm h20 by side"] = c20.groupby("side").apply(summ)
    c20["q"] = pd.qcut(c20.sr, 5, labels=False)
    out["calm h20 by quintile: mean ex"] = c20.groupby("q").agg(n=("ex", "size"), sr=("sr", "mean"), ex=("ex", "mean"), fwd=("fwd", "mean"))
    out["calm h20 by trend"] = c20.groupby("tr").apply(summ)
    out["calm h20 by coin"] = c20.groupby("coin").apply(summ)
    out["calm h20 by year"] = c20.groupby("year").apply(summ)
    c10 = calm[calm.h == 10].copy()
    c10["side"] = np.where(c10.sr > 0, "up", "down")
    out["calm h10 by side"] = c10.groupby("side").apply(summ)
    out["calm h10 by trend"] = c10.groupby("tr").apply(summ)
    return out

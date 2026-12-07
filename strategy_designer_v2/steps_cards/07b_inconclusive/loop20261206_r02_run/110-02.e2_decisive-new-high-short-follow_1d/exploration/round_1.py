def explore(data):
    import numpy as np, pandas as pd, json, ast
    bars = data["bars"]
    rows = []
    coinmean = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (5, 10, 20)}
        for w, df in wins.items():
            c = df["close"].values
            n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        coinmean[coin] = {h: np.mean(v) if len(v) else np.nan for h, v in allr.items()}
        for w, df in wins.items():
            c = df["close"].values
            n = len(c)
            f = df["forecast"].values
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            year = pd.to_datetime(df["timestamp"]).dt.year.values
            for start in range(0, n, 10):
                for t in range(start, min(start + 10, n)):
                    if f[t] > 0 and rc[t]:
                        lo = max(0, t - 90)
                        prior = c[lo:t]
                        if len(prior) == 0:
                            break
                        ph = prior.max()
                        margin = c[t] / ph - 1
                        # age of the peak: bars since the prior max was set
                        age_peak = t - (lo + int(np.argmax(prior)))
                        # how long since price was at least this high (censored by window start)
                        above = np.where(c[:t] >= c[t])[0]
                        age_level = t - above[-1] if len(above) else t
                        cens = len(above) == 0
                        r = {}
                        for h in (5, 10, 20):
                            r[h] = (c[t + h] / c[t] - 1 - coinmean[coin][h]) if t + h < n else np.nan
                        # fell back below old peak within 10 bars
                        fb = (c[t + 1:min(t + 11, n)] < ph).any() if t + 1 < n else np.nan
                        rows.append(dict(coin=coin, win=w, year=year[t], t=t, fc=f[t], margin=margin,
                                         age_peak=age_peak, age_level=age_level, cens=cens,
                                         x5=r[5], x10=r[10], x20=r[20], fellback=fb))
                        break
    d = pd.DataFrame(rows)
    out = {}
    def summ(g, col="x10"):
        v = g[col].dropna()
        return pd.Series(dict(n=len(v), mean=v.mean(), t=v.mean() / (v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 2 else np.nan))
    out["all"] = pd.DataFrame({h: summ(d, h) for h in ["x5", "x10", "x20"]})
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_window"] = d.groupby("win").apply(summ)
    out["by_year"] = d.groupby("year").apply(summ)
    d["fc_q"] = pd.qcut(d["fc"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    d["m_q"] = pd.qcut(d["margin"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    d["age_q"] = pd.qcut(d["age_level"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    d["agep_q"] = pd.qcut(d["age_peak"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    for k in ["fc_q", "m_q", "age_q", "agep_q"]:
        out["by_" + k] = d.groupby(k).apply(summ)
        out["by_" + k + "_x20"] = d.groupby(k).apply(lambda g: summ(g, "x20"))
    out["ranges"] = d[["fc", "margin", "age_peak", "age_level"]].describe().T
    out["spearman"] = pd.Series({c: d[[c, "x10"]].dropna().corr(method="spearman").iloc[0, 1]
                                 for c in ["fc", "margin", "age_peak", "age_level"]})
    out["fellback_share"] = float(d["fellback"].dropna().astype(float).mean())
    out["cens_share"] = float(d["cens"].mean())
    return out

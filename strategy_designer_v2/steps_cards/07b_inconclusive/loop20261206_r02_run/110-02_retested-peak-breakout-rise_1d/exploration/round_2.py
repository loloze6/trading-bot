def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = 20
    out = {}
    drift = {}; drift40 = {}
    for c, ws in bars.items():
        r = []; r4 = []
        for w, b in ws.items():
            cl = b["close"].values
            for i in range(0, len(cl) - H, H):
                r.append(cl[i + H] / cl[i] - 1)
            for i in range(0, len(cl) - 40, 40):
                r4.append(cl[i + 40] / cl[i] - 1)
        drift[c] = np.mean(r) if r else np.nan
        drift40[c] = np.mean(r4) if r4 else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            n = len(b)
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            f = np.where(rc, b["forecast"].fillna(0).values, 0)
            ts = pd.to_datetime(b["timestamp"])
            low = 0.0; used = set()
            for i in range(n):
                if f[i] - low >= 2:
                    cell = i // H
                    if cell not in used and i + H < n:
                        used.add(cell)
                        lo = max(0, i - 90)
                        prior = cl[lo:i]
                        if len(prior) >= 10:
                            pk = prior.max(); age = len(prior) - 1 - prior.argmax()
                            touches = int(((prior >= pk * 0.98) & (prior < pk)).sum())
                            margin = cl[i] / pk - 1
                            ath = cl[i] >= cl[:i].max() if i > 0 else True
                        else:
                            pk = np.nan; age = np.nan; touches = np.nan; margin = np.nan; ath = np.nan
                        fallback = float(cl[i + 1:i + H + 1].min() < pk) if pk == pk else np.nan
                        r40 = cl[i + 40] / cl[i] - 1 if i + 40 < n else np.nan
                        rows.append(dict(coin=c, day=ts[i].normalize(), f=f[i],
                                         u=cl[i + H] / cl[i] - 1 - drift[c],
                                         u40=r40 - drift40[c] if r40 == r40 else np.nan,
                                         age=age, touches=touches, margin=margin, ath=ath,
                                         fallback=fallback))
                    low = f[i]
                else:
                    low = min(low, f[i])
    d = pd.DataFrame(rows)
    def tday(x, col="u"):
        x = x.dropna(subset=[col])
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(x) if len(dev) > 1 else np.nan
        return pd.Series(dict(n=len(x), days=len(dev), mean=m, t=m / se if se else np.nan,
                              median=x[col].median(), share_pos=(x[col] > 0).mean()))
    out["u40 all"] = tday(d, "u40")
    sp = {}
    for v in ["age", "touches", "margin", "f"]:
        x = d.dropna(subset=[v, "u"])
        sp[v] = pd.Series(dict(spearman=stats.spearmanr(x[v], x["u"]).correlation,
                               p=stats.spearmanr(x[v], x["u"]).pvalue, n=len(x)))
    out["rank corr with u20"] = pd.DataFrame(sp).T
    d["age_q"] = pd.qcut(d["age"].rank(method="first"), 3, labels=["recent", "mid", "old"])
    out["by peak age tercile"] = d.groupby("age_q").apply(tday)
    out["age tercile bounds (days)"] = d.groupby("age_q")["age"].agg(["min", "max"])
    d["tq"] = pd.cut(d["touches"], [-1, 0, 2, 1000], labels=["0", "1-2", "3+"])
    out["by touches"] = d.groupby("tq").apply(tday)
    out["by all-time high"] = d.groupby("ath").apply(tday)
    out["fall back below peak within 20d share"] = d["fallback"].mean()
    out["u20 by fallback"] = d.groupby("fallback").apply(tday)
    return out

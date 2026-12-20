def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lc = np.log(b["close"].astype(float).values)
            mr = b["market_return"].astype(float).fillna(0).values
            cmr = np.concatenate([[0], np.cumsum(mr)])
            n = len(b)
            f = b["forecast"].astype(float).values
            raw = b["debug_info.components.lead20.last_history_value"].astype(float).values
            rec5 = b["debug_info.components.rel5.last_history_value"].astype(float).values
            for t in range(0, n, 5):
                r = {"coin": coin, "w": w, "t": t, "f": f[t], "raw": raw[t],
                     "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t],
                     "day": str(b["timestamp"].iloc[t])[:10],
                     "year": str(b["timestamp"].iloc[t])[:4]}
                if t >= 20:
                    r["lead20"] = (lc[t]-lc[t-20]) - (cmr[t+1]-cmr[t-19])
                if t >= 60:
                    r["lead60"] = (lc[t]-lc[t-60]) - (cmr[t+1]-cmr[t-59])
                if t + 5 < n:
                    r["rec5"] = rec5[t+5]
                    r["my5"] = (lc[t+5]-lc[t]) - (cmr[t+6]-cmr[t+1])
                if t + 20 < n:
                    r["my20"] = (lc[t+20]-lc[t]) - (cmr[t+21]-cmr[t+1])
                rows.append(r)
    d = pd.DataFrame(rows)
    def st(sub, x, y):
        s = sub.dropna(subset=[x, y])
        if len(s) < 30: return pd.Series({"slope": np.nan, "t": np.nan, "n": len(s)})
        yy = s[y] - s.groupby("coin")[y].transform("mean")
        xx = s[x]
        b_ = np.cov(xx, yy)[0,1]/np.var(xx, ddof=1)
        e = yy - yy.mean() - b_*(xx-xx.mean())
        xc = xx - xx.mean()
        g = (xc*e).groupby(s["day"]).sum()
        se = np.sqrt((g**2).sum())/(xc**2).sum()
        return pd.Series({"slope": b_, "t": b_/se, "n": len(s), "days": s["day"].nunique()})
    out = {}
    out["check_rec5_vs_my5_corr"] = float(d[["rec5","my5"]].dropna().corr().iloc[0,1])
    out["f_on_rec5"] = st(d, "f", "rec5")
    out["f_on_my5"] = st(d, "f", "my5")
    out["rawlead20_on_my5"] = st(d, "lead20", "my5")
    out["rawlead60_on_my5"] = st(d, "lead60", "my5")
    out["rawlead20_on_my20"] = st(d[d["t"] % 20 == 0], "lead20", "my20")
    out["f_by_year"] = d.groupby("year").apply(lambda g: st(g, "f", "my5"))
    out["raw_by_trend"] = d.groupby("trend").apply(lambda g: st(g, "lead20", "my5"))
    out["raw_by_agit"] = d.groupby("agit").apply(lambda g: st(g, "lead20", "my5"))
    d["rq"] = pd.qcut(d["lead20"], 5, labels=False)
    d["dm5"] = d["my5"] - d.groupby("coin")["my5"].transform("mean")
    out["raw_quintile"] = d.groupby("rq").agg(lead=("lead20","mean"), next5=("dm5","mean"), n=("dm5","count"))
    return out

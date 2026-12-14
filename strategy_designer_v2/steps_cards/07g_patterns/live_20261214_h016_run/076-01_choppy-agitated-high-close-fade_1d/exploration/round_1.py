def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = (h - l).replace(0, np.nan)
            b["cl"] = 2*(c-l)/rng - 1
            b["r1"] = c.pct_change()
            b["r3"] = c/c.shift(3)-1
            b["r5"] = c/c.shift(5)-1
            b["r10"] = c/c.shift(10)-1
            b["r20"] = c/c.shift(20)-1
            b["vol20"] = b["r1"].rolling(20).std()
            b["width"] = (h-l)/c
            b["wrel"] = b["width"]/b["width"].rolling(20).mean()
            b["vrel"] = b["volume"]/b["volume"].rolling(20).mean()
            b["body"] = (c-o)/rng
            b["hi20"] = c/h.rolling(20).max()-1
            b["lo20"] = c/l.rolling(20).min()-1
            b["nxt"] = c.shift(-1)/c - 1
            b["nxt3"] = c.shift(-3)/c - 1
            b["coin"] = coin; b["win"] = w
            b["day"] = b["ts"].dt.floor("D")
            b["wd"] = b["ts"].dt.weekday
            b["year"] = b["ts"].dt.year
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    drift = d.groupby("coin")["nxt"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(drift)
    d["sex"] = -d["ex"]  # short excess
    ca = d[(d.regime_trend=="choppy")&(d.regime_agitation=="agitated")].dropna(subset=["nxt"]).copy()
    out = {}
    out["n_ca_bars"] = len(ca)
    def tday(s, days):
        g = pd.DataFrame({"v": s - s.mean(), "d": days}).groupby("d")["v"].sum()
        se = np.sqrt((g**2).sum())/len(s)
        return s.mean()/se if se > 0 else np.nan
    def tab(col, q=5, df=ca, tgt="sex"):
        x = df.dropna(subset=[col, tgt]).copy()
        x["q"] = pd.qcut(x[col].rank(method="first"), q, labels=False)
        r = x.groupby("q").apply(lambda g: pd.Series({"lo": g[col].min(), "hi": g[col].max(), "n": len(g),
            "short_ex_bps": g[tgt].mean()*1e4, "t_day": tday(g[tgt], g["day"])}))
        return r
    for col in ["cl","r1","r3","r5","r10","r20","wrel","vrel","body","hi20","lo20","vol20"]:
        out["CA quintile "+col] = tab(col)
    # same close-location table in other regimes for comparison
    oth = d[~((d.regime_trend=="choppy")&(d.regime_agitation=="agitated"))&(d.regime_trend!="unknown")].dropna(subset=["nxt"])
    out["OTHER cl quintile"] = tab("cl", df=oth)
    out["CA weekday short_ex_bps"] = ca.groupby("wd")["sex"].agg(["count","mean"]).assign(mean=lambda x: x["mean"]*1e4)
    out["CA year short_ex_bps"] = ca.groupby("year")["sex"].agg(["count","mean"]).assign(mean=lambda x: x["mean"]*1e4)
    out["CA coin short_ex_bps"] = ca.groupby("coin")["sex"].agg(["count","mean"]).assign(mean=lambda x: x["mean"]*1e4)
    # book: daily returns on CA days, held positions
    pos = ca["postRebalance_current_allocation"]
    ca["gain"] = pos*ca["nxt"]
    out["CA book gain by cl quintile (bps)"] = ca.assign(q=pd.qcut(ca["cl"].rank(method="first"),5,labels=False)).groupby("q")["gain"].agg(["count","mean"]).assign(mean=lambda x: x["mean"]*1e4)
    return out

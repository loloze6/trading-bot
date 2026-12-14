def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # coin mean returns over all windows (non-overlapping) for h=2,5
        allr = {2: [], 5: []}
        frames = []
        for w, df in wins.items():
            d = df[["timestamp","open","high","low","close","volume","regime_trend","regime_agitation","forecast","postRebalance_current_allocation"]].copy().reset_index(drop=True)
            d["ts"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce") if not np.issubdtype(d["timestamp"].dtype, np.number) else pd.to_datetime(d["timestamp"], unit="ms", utc=True)
            c = d["close"]
            for h in (2,5):
                fr = c.shift(-h)/c - 1
                d[f"f{h}"] = fr
                allr[h] += list(fr.iloc[::h].dropna())
            r = c.pct_change()
            sd = r.rolling(20).std()
            d["vr"] = np.log(d["volume"]/d["volume"].shift(1).rolling(20).mean())
            rng = (d["high"]-d["low"]).replace(0,np.nan)
            d["clv"] = (c-d["low"])/rng
            d["r1s"] = r/sd
            d["r5s"] = (c/c.shift(5)-1)/(sd*np.sqrt(5))
            d["r20s"] = (c/c.shift(20)-1)/(sd*np.sqrt(20))
            d["dhi"] = c/d["high"].rolling(20).max()-1
            d["rngs"] = (rng/c)/((rng/c).rolling(20).mean())
            d["sd20"] = sd
            d["wd"] = d["ts"].dt.weekday
            d["pos"] = np.arange(len(d))
            d["coin"] = coin; d["win"] = w
            frames.append(d)
        m = {h: np.mean(allr[h]) for h in (2,5)}
        for d in frames:
            for h in (2,5):
                d[f"x{h}"] = -(d[f"f{h}"]-m[h])
                d[f"g{h}"] = d["pos"] % h == 0
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A["ts"].dt.floor("D")
    R = A[(A.regime_trend=="rising")&(A.regime_agitation=="calm")]
    out = {}
    def tclust(s, days):
        s = s.dropna(); dd = days.loc[s.index]
        dev = (s - s.mean()).groupby(dd).sum()
        G = len(dev); n = len(s)
        se = np.sqrt(G/(G-1)*(dev**2).sum())/n if G>1 else np.nan
        return s.mean()/se if se else np.nan
    res = []
    for h in (2,5):
        G = R[R[f"g{h}"]]
        for f in ["vr","clv","r1s","r5s","r20s","dhi","rngs","sd20"]:
            g = G.dropna(subset=[f, f"x{h}"])
            try:
                q = pd.qcut(g[f], 5, labels=False, duplicates="drop")
            except Exception:
                continue
            for k in sorted(q.unique()):
                s = g.loc[q==k, f"x{h}"]
                res.append({"h":h,"feat":f,"q":k,"fmean":g.loc[q==k,f].mean(),"n":len(s),"exfall%":100*s.mean(),"t":tclust(s,g["day"])})
    out["quintiles_risingcalm"] = pd.DataFrame(res).round(3).iloc[:40]
    out["quintiles_risingcalm_b"] = pd.DataFrame(res).round(3).iloc[40:80]
    out["quintiles_risingcalm_c"] = pd.DataFrame(res).round(3).iloc[80:]
    G2 = R[R.g2]
    out["weekday_h2"] = G2.groupby("wd")["x2"].agg(["count","mean"]).assign(mean=lambda x: x["mean"]*100).round(3)
    out["n_rc_bars"] = len(R)
    return out

def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        allr = {2: [], 5: []}
        frames = []
        for w, df in wins.items():
            d = df[["timestamp","open","high","low","close","volume","regime_trend","regime_agitation","forecast","postRebalance_current_allocation"]].copy().reset_index(drop=True)
            if pd.api.types.is_numeric_dtype(d["timestamp"]):
                d["ts"] = pd.to_datetime(d["timestamp"], unit="ms", utc=True)
            else:
                d["ts"] = pd.to_datetime(d["timestamp"], utc=True, errors="coerce")
            c = d["close"].astype(float)
            for h in (2,5):
                fr = c.shift(-h)/c - 1
                d[f"f{h}"] = fr
                allr[h] += list(fr.iloc[::h].dropna())
            r = c.pct_change()
            sd = r.rolling(20).std()
            d["r1"] = r
            d["vr"] = np.log(d["volume"]/d["volume"].shift(1).rolling(20).mean())
            rng = (d["high"]-d["low"]).replace(0,np.nan)
            d["clv"] = (c-d["low"])/rng
            d["r1s"] = r/sd
            d["r5s"] = (c/c.shift(5)-1)/(sd*np.sqrt(5))
            d["r20s"] = (c/c.shift(20)-1)/(sd*np.sqrt(20))
            d["dhi"] = c/d["high"].rolling(20).max()-1
            d["rngs"] = (rng/c)/((rng/c).rolling(20).mean())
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
        for f in ["vr","clv","r1s","r5s","r20s","dhi","rngs"]:
            g = G.dropna(subset=[f, f"x{h}"])
            q = pd.qcut(g[f], 5, labels=False, duplicates="drop")
            for k in sorted(q.unique()):
                s = g.loc[q==k, f"x{h}"]
                res.append({"h":h,"feat":f,"q":k,"fmean":g.loc[q==k,f].mean(),"n":len(s),"exfall%":100*s.mean(),"t":tclust(s,g["day"])})
    D = pd.DataFrame(res).round(3)
    out["q_h2"] = D[D.h==2].reset_index(drop=True)
    out["q_h5"] = D[D.h==5].reset_index(drop=True)
    G2 = R[R.g2].dropna(subset=["vr","x2","r1","clv"])
    G2 = G2.assign(thin=G2.vr<0, up=G2.r1>0, hiclose=G2.clv>0.5)
    res2 = []
    for keys, g in G2.groupby(["thin","up","hiclose"]):
        res2.append({"thin":keys[0],"up":keys[1],"hiclose":keys[2],"n":len(g),"exfall%":100*g.x2.mean(),"t":tclust(g.x2,G2["day"])})
    out["thin_x_dir_x_close_h2"] = pd.DataFrame(res2).round(3)
    out["weekday_h2"] = G2.groupby("wd")["x2"].agg(["count","mean"]).assign(mean=lambda x: x["mean"]*100).round(3)
    out["year_thin_h2"] = G2[G2.thin].groupby(G2[G2.thin].ts.dt.year)["x2"].agg(["count","mean"]).assign(mean=lambda x: x["mean"]*100).round(3)
    # book: daily returns on rising calm days, by weekday and position sign
    days = data["days"]
    bk = []
    for coin, wins in days.items():
        for w, dd in wins.items():
            b = bars[coin][w]
            last = b.copy()
            ts = pd.to_datetime(last["timestamp"], unit="ms", utc=True) if pd.api.types.is_numeric_dtype(last["timestamp"]) else pd.to_datetime(last["timestamp"], utc=True, errors="coerce")
            last = last.assign(day=ts.dt.floor("D")).groupby("day").last()[["regime_trend","regime_agitation","postRebalance_current_allocation"]]
            x = dd.copy(); x["day"] = pd.to_datetime(x["day"], utc=True)
            x = x.set_index("day").join(last.shift(1).rename(columns=lambda c: "prev_"+c))
            x["coin"] = coin
            bk.append(x)
    B = pd.concat(bk)
    B = B[(B.prev_regime_trend=="rising")&(B.prev_regime_agitation=="calm")]
    B["inpos"] = B.prev_postRebalance_current_allocation.fillna(0) < 0
    out["book_inpos"] = B.groupby("inpos")[["book_return","coin_return"]].agg(["count","mean"]).round(5)
    out["book_mean_daily"] = float(B.book_return.mean())
    return out

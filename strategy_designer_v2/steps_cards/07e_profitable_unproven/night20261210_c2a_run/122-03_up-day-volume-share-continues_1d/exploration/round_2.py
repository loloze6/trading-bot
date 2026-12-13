def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    grid = []
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            up = (c > c.shift(1)).astype(float)
            share = (v*up).rolling(10).sum() / v.rolling(10).sum()
            vrel = v.rolling(10).mean()/v.rolling(60).mean()
            vrel_up = (v*up).rolling(10).sum()/ (v.rolling(60).mean()*10)
            pos = b["postRebalance_current_allocation"].astype(float)
            r1 = c.shift(-1)/c - 1
            for i in range(len(b)):
                rows.append((coin, w, b["timestamp"].iloc[i], b["regime_trend"].iloc[i], pos.iloc[i], r1.iloc[i]))
            for h in (1, 3, 5):
                for i in range(0, len(b)-h, h):
                    grid.append((coin, w, h, b["timestamp"].iloc[i], b["regime_trend"].iloc[i], b["regime_agitation"].iloc[i],
                                 c.iloc[i+h]/c.iloc[i]-1, share.iloc[i], vrel.iloc[i], vrel_up.iloc[i]))
    d = pd.DataFrame(rows, columns=["coin","w","ts","trend","pos","r1"])
    mu = d.groupby("coin")["r1"].mean(); d["mu"] = d["coin"].map(mu)
    r = d[(d["trend"]=="rising") & d["r1"].notna()].copy()
    r["timing"] = r["pos"]*(r["r1"]-r["mu"])
    dt = r.groupby("ts")["timing"].mean()
    out["timing part per day: mean bps, t, days"] = pd.Series({"mean_bps": dt.mean()*1e4, "t": dt.mean()/(dt.std()/np.sqrt(len(dt))), "days": len(dt)})
    G = pd.DataFrame(grid, columns=["coin","w","h","ts","trend","agit","ret","share","vrel","vrel_up"])
    G["ex"] = G["ret"] - G.groupby(["coin","h"])["ret"].transform("mean")
    G["year"] = pd.to_datetime(G["ts"]).dt.year
    def reg(s, var):
        q = s[[var,"ex"]].dropna()
        if len(q) < 25: return (len(q), np.nan, np.nan)
        lr = stats.linregress(q[var], q["ex"]); return (len(q), lr.slope*q[var].std(), lr.slope/lr.stderr)
    res = []
    for (h, tr, ag), s in G.groupby(["h","trend","agit"]):
        for var in ["share","vrel","vrel_up"]:
            res.append((h, tr, ag, var) + reg(s, var))
    out["slope per sd, t by trend x agitation"] = pd.DataFrame(res, columns=["h","trend","agit","var","n","slope_1sd","t"]).query("trend!='unknown'")
    rc = G[(G["trend"]=="rising")&(G["agit"]=="calm")&(G["h"]==3)]
    out["rising calm h3 vrel by coin"] = pd.DataFrame([(k,)+reg(s,"vrel") for k,s in rc.groupby("coin")], columns=["coin","n","slope","t"])
    out["rising calm h3 vrel by year"] = pd.DataFrame([(k,)+reg(s,"vrel") for k,s in rc.groupby("year")], columns=["year","n","slope","t"])
    ch = G[(G["trend"]=="choppy")&(G["h"]==1)]
    out["choppy h1 share by coin"] = pd.DataFrame([(k,)+reg(s,"share") for k,s in ch.groupby("coin")], columns=["coin","n","slope","t"])
    out["choppy h1 share by year"] = pd.DataFrame([(k,)+reg(s,"share") for k,s in ch.groupby("year")], columns=["year","n","slope","t"])
    ch3 = G[(G["trend"]=="choppy")&(G["h"]==3)].dropna(subset=["share"]).copy()
    ch3["tq"] = pd.qcut(ch3["share"], 3, labels=["low","mid","high"])
    out["choppy h3 excess by share third"] = ch3.groupby("tq")["ex"].agg(["count","mean"])
    return out

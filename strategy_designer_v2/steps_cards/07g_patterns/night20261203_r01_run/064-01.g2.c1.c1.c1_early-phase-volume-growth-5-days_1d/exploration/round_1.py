def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    allgrid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            n = len(b)
            b["fwd5"] = c.shift(-5)/c - 1
            b["fwd3"] = c.shift(-3)/c - 1
            b["r1"] = c.pct_change()
            b["r5"] = c/c.shift(5) - 1
            b["r20"] = c/c.shift(20) - 1
            b["rng"] = (b["high"]-b["low"])/c
            b["clpos"] = (c-b["low"])/(b["high"]-b["low"]).replace(0,np.nan)
            b["vol20"] = b["r1"].rolling(20).std()
            b["rng_rel"] = b["rng"]/b["rng"].rolling(20).mean()
            b["v_rel"] = np.log(v/v.rolling(20).mean())
            b["hi20"] = c/c.rolling(20).max()-1
            b["z5"] = b["r5"]/(b["vol20"]*np.sqrt(5))
            b["z1"] = b["r1"]/b["vol20"]
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["ra"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["pos"] = np.arange(n)
            g = b[(b["pos"]%5==0)&b["fwd5"].notna()]
            allgrid.append(g)
    G = pd.concat(allgrid)
    # coin mean 5d return over all windows
    cm = G.groupby("coin")["fwd5"].mean()
    G["ex5"] = G["fwd5"] - G["coin"].map(cm)
    out["grid counts by regime"] = G.groupby(["regime_trend","regime_agitation"])["ex5"].agg(["count","mean"])
    R = G[G["ra"]].copy()
    out["RA cases"] = len(R)
    feats = ["r1","r5","r20","rng","clpos","vol20","rng_rel","v_rel","hi20","z5","z1"]
    res = []
    for f in feats:
        d = R[[f,"ex5","day"]].dropna()
        if len(d) < 30: continue
        d["q"] = pd.qcut(d[f].rank(method="first"), 5, labels=False)
        qm = d.groupby("q")["ex5"].mean()
        # day-clustered slope t approx: aggregate per day
        x = (d[f]-d[f].mean())/d[f].std()
        sl, ic, r, p, se = stats.linregress(x, d["ex5"])
        res.append([f, len(d), sl, sl/se, r] + list(qm.values))
    out["RA feature vs ex5 (std slope, t, r, q1..q5 means)"] = pd.DataFrame(res, columns=["f","n","slope","t","r","q1","q2","q3","q4","q5"]).round(4)
    out["RA by weekday"] = R.groupby("wd")["ex5"].agg(["count","mean"]).round(4)
    out["RA by year"] = R.groupby(pd.to_datetime(R["timestamp"]).dt.year)["ex5"].agg(["count","mean"]).round(4)
    out["RA by coin"] = R.groupby("coin")["ex5"].agg(["count","mean"]).round(4)
    # book
    ds = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            ds.append(d.assign(coin=coin, win=w))
    D = pd.concat(ds)
    out["book ret by coin"] = D.groupby("coin")["book_return"].agg(["count","mean","std"]).round(5)
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            tr.append(t.assign(coin=coin))
    T = pd.concat(tr)
    out["trades by side"] = T.groupby("side")["net_profit_loss_percent"].agg(["count","mean","std"]).round(3)
    return out

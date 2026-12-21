def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]
    frames = []
    for c in bars:
        for w in bars[c]:
            b = bars[c][w].reset_index(drop=True).copy()
            cl = b["close"]
            r = cl.pct_change()
            b["z"] = r / r.rolling(20).std()
            b["r20"] = cl / cl.shift(20) - 1
            b["coin"] = c; b["w"] = w; b["pos_i"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["clv"] = cl.values
            frames.append(b[["coin","w","pos_i","day","z","r20","clv","forecast","regime_agitation","regime_trend","postRebalance_current_allocation"]])
    B = pd.concat(frames)
    res = []
    for h in [3,5,10]:
        parts = []
        for (c,w), b in B.groupby(["coin","w"]):
            b = b.sort_values("pos_i")
            cl = b["clv"].values
            idx = np.arange(0, len(b)-h, h)
            x = b.iloc[idx].copy()
            x["fr"] = cl[idx+h]/cl[idx]-1
            parts.append(x)
        G = pd.concat(parts)
        mu = G.groupby("coin")["fr"].mean()
        G["ex"] = G["fr"] - G["coin"].map(mu)
        def stat(K, label):
            K = K.dropna(subset=["ex"])
            if len(K) < 10: return
            g = K.groupby("day")["ex"].sum(); n=len(K); dN=len(g)
            m = K.ex.mean(); se = np.sqrt((g**2).sum()*dN/(dN-1))/n
            q = pd.qcut(K.z.rank(method="first"),3,labels=False)
            res.append({"h":h,"group":label,"n":n,"days":dN,"ex_%":m*100,"t":m/se,
                        "tot_%":K.fr.mean()*100,"top_bot_%":(K.ex[q==2].mean()-K.ex[q==0].mean())*100})
        up = G[G.z>0]
        stat(up[(up.r20>0)], "rise&r20>0 all")
        stat(up[(up.r20>0)&(up.regime_agitation=="agitated")], "rise&r20>0 agitated")
        stat(up[(up.r20>0)&(up.regime_agitation=="calm")], "rise&r20>0 calm")
        stat(up[(up.r20>0)&(up.regime_agitation=="unknown")], "rise&r20>0 unknown")
        stat(up[(up.r20<=0)&(up.regime_agitation=="agitated")], "rise&r20<=0 agitated")
        stat(up[up.regime_agitation=="agitated"], "rise any agitated")
        stat(G[(G.z<=0)&(G.regime_agitation=="agitated")], "fall agitated")
        stat(G[(G.z<=0)&(G.regime_agitation=="calm")], "fall calm")
    out["cases"] = pd.DataFrame(res)
    # book by agitation: in-position days, market part vs timing
    d = data["days"]; rows=[]
    for c in d:
        allr = pd.concat([d[c][w]["coin_return"] for w in d[c]]).dropna(); m = allr.mean()
        for w in d[c]:
            x = d[c][w].copy(); x["day"]=pd.to_datetime(x["day"]).dt.floor("D")
            b = B[(B.coin==c)&(B.w==w)].groupby("day").last()
            x = x.set_index("day")
            x["pos"] = b["postRebalance_current_allocation"].reindex(x.index).shift(1)
            x["ag"] = b["regime_agitation"].reindex(x.index).shift(1)
            x["mkt"] = x["pos"]*m
            rows.append(x)
    X = pd.concat(rows).dropna(subset=["book_return"])
    out["book_by_agit"] = X.groupby("ag").agg(n=("book_return","size"), book_bps=("book_return",lambda s:s.mean()*1e4),
        mkt_bps=("mkt",lambda s:s.mean()*1e4), sum_book=("book_return","sum"), sum_mkt=("mkt","sum"))
    return out

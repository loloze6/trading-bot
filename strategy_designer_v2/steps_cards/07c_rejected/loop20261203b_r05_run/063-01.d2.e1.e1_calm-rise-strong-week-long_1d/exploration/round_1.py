def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df[["close","regime_trend","regime_agitation"]].copy().reset_index(drop=True)
            r1 = d["close"].pct_change()
            vol = r1.rolling(30).std()
            d["z1"] = r1/vol
            d["z5"] = (d["close"]/d["close"].shift(5)-1)/(vol*np.sqrt(5))
            d["z20"] = (d["close"]/d["close"].shift(20)-1)/(vol*np.sqrt(20))
            for h in [1,3,5,10,20]:
                d[f"f{h}"] = d["close"].shift(-h)/d["close"]-1
            d["pos"] = np.arange(len(d))
            d["coin"]=coin; d["win"]=w
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    A["rc"] = (A.regime_trend=="rising")&(A.regime_agitation=="calm")
    out = {}
    summ = []
    for h in [1,3,5,10,20]:
        G = A[(A.pos % h)==0].dropna(subset=[f"f{h}"]).copy()
        drift = G.groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
        for sig in ["z1","z5","z20"]:
            for reg, sub in [("rc", G[G.rc]), ("all", G)]:
                s = sub.dropna(subset=[sig,"ex"])
                if len(s) < 20: continue
                sl = stats.linregress(s[sig], s["ex"])
                q = pd.qcut(s[sig], 3, labels=["lo","mid","hi"])
                m = s.groupby(q)["ex"].mean()
                summ.append({"h":h,"sig":sig,"reg":reg,"n":len(s),"slope_t":round(sl.slope/sl.stderr,2),
                             "ex_lo%":round(m["lo"]*100,2),"ex_mid%":round(m["mid"]*100,2),"ex_hi%":round(m["hi"]*100,2),
                             "drift%":round(sub[f"f{h}"].mean()*100,2)})
    out["slopes"] = pd.DataFrame(summ)
    # per coin, rising calm, z5, h=10 and h=5
    pc=[]
    for h in [5,10]:
        G = A[(A.pos % h)==0].dropna(subset=[f"f{h}"]).copy()
        drift = G.groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
        G["year"]=0
        s = G[G.rc].dropna(subset=["z5","z1"])
        for c, g in s.groupby("coin"):
            if len(g)<8: continue
            for sig in ["z1","z5"]:
                sl = stats.linregress(g[sig], g["ex"])
                pc.append({"h":h,"coin":c,"sig":sig,"n":len(g),"slope_t":round(sl.slope/sl.stderr,2),"mean_ex%":round(g.ex.mean()*100,2)})
    out["per_coin_rc"] = pd.DataFrame(pc)
    out["rc_share_bars"] = float(A.rc.mean())
    return out

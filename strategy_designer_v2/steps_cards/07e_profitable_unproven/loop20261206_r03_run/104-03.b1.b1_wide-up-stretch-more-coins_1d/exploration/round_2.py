def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    res = []
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"]
            hi3 = b["high"].rolling(3).max(); lo3 = b["low"].rolling(3).min()
            rng = (b["high"]-b["low"]).rolling(20).mean()
            st = (hi3-lo3)/rng
            vol = cl.pct_change().rolling(20).std()
            hi10 = b["high"].rolling(10).max(); lo10 = b["low"].rolling(10).min()
            inreg = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in [5,10]:
                fwd = cl.shift(-h)/cl-1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "r3": cl/cl.shift(3)-1, "r5": cl/cl.shift(5)-1, "r10": cl/cl.shift(10)-1,
                    "r20": cl/cl.shift(20)-1, "st": st,
                    "r3v": (cl/cl.shift(3)-1)/(vol*np.sqrt(3)),
                    "r10v": (cl/cl.shift(10)-1)/(vol*np.sqrt(10)),
                    "sst": st*np.sign(cl/cl.shift(3)-1),
                    "pos10": (cl-lo10)/(hi10-lo10),
                    "fwd": fwd, "inreg": inreg, "year": yr}).iloc[idx]
                d["coin"]=c; d["h"]=h; d["win"]=w
                res.append(d)
    D = pd.concat(res, ignore_index=True)
    D["hold"] = D.groupby(["coin","h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"]-D["hold"]
    D = D.dropna(subset=["fwd","r20","st","r10v"])
    pr = []
    for h in [5,10]:
        s = D[(D.h==h)&D.inreg]
        for v in ["r3","r5","r10","r20","r3v","r10v","st","sst","pos10"]:
            lr = stats.linregress(s[v], s.ex)
            pr.append({"h":h,"var":v,"n":len(s),"t":lr.slope/lr.stderr,"corr":lr.rvalue})
    out["predictors_regime"] = pd.DataFrame(pr)
    s = D[(D.h==10)&D.inreg].copy()
    for v in ["r3v","r10v"]:
        s["q"] = pd.qcut(s[v], 5, labels=False)
        out["q_"+v+"_h10"] = s.groupby("q").agg(n=("ex","size"), v=(v,"mean"), ex=("ex","mean"), fwd=("fwd","mean"))
    # stability by year and by coin, r3v and r10v at h10
    yy = []
    for g, ss in s.groupby("year"):
        if len(ss) >= 8:
            for v in ["r3v","r10v"]:
                lr = stats.linregress(ss[v], ss.ex)
                yy.append({"year":g,"var":v,"n":len(ss),"corr":lr.rvalue})
    out["by_year_h10"] = pd.DataFrame(yy)
    cc = []
    for g, ss in s.groupby("coin"):
        if len(ss) >= 8:
            for v in ["r3v","r10v"]:
                lr = stats.linregress(ss[v], ss.ex)
                cc.append({"coin":g,"var":v,"n":len(ss),"corr":lr.rvalue})
    out["by_coin_h10"] = pd.DataFrame(cc)
    # outside regime same predictors h10
    o = D[(D.h==10)&(~D.inreg)]
    oo=[]
    for v in ["r3v","r10v","st"]:
        lr = stats.linregress(o[v], o.ex)
        oo.append({"var":v,"n":len(o),"t":lr.slope/lr.stderr})
    out["outside_h10"] = pd.DataFrame(oo)
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    coinmean = {}
    for coin, wins in data["bars"].items():
        for h in [1,2,3,5,10]:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c)-h, h):
                    rs.append(c[i+h]/c[i]-1)
            coinmean[(coin,h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            r3 = c/c.shift(3)-1
            vr = np.log(v.rolling(3).mean()/v.rolling(20).mean())
            r10 = c/c.shift(10)-1
            cc = (b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            for h in [1,2,3,5,10]:
                fwd = c.shift(-h)/c-1
                for i in range(0, len(b)-h, h):
                    rows.append(dict(coin=coin, w=w, h=h, cc=bool(cc[i]), r3=r3[i], vr=vr[i], r10=r10[i],
                                     ret=fwd[i], ex=fwd[i]-coinmean[(coin,h)], year=b["timestamp"].iloc[i].year if hasattr(b["timestamp"].iloc[i],'year') else pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows).dropna(subset=["r3","vr","ret"])
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g.ex.mean(), mean_ret=g.ret.mean(), t=g.ex.mean()/(g.ex.std()/np.sqrt(len(g))) if len(g)>2 else np.nan))
    cc = df[df.cc]
    fall = cc[cc.r3<0]
    rise = cc[cc.r3>=0]
    out["cc fall by horizon"] = fall.groupby("h").apply(summ)
    out["cc rise by horizon"] = rise.groupby("h").apply(summ)
    tab = []
    for h in [1,2,3,5,10]:
        f = fall[fall.h==h].copy()
        f["vq"] = pd.qcut(f.vr, 3, labels=["light","mid","heavy"])
        for q, g in f.groupby("vq"):
            s = summ(g); s["h"]=h; s["vq"]=q; tab.append(s)
        sl = stats.linregress(f.vr, f.ex)
        out[f"slope ex on vr h{h}"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(f)}"
        sl2 = stats.linregress(f.r3, f.ex)
        out[f"slope ex on r3 h{h}"] = f"slope {sl2.slope:.4f} t {sl2.slope/sl2.stderr:.2f}"
    out["cc fall by vol tercile"] = pd.DataFrame(tab)
    f5 = fall[fall.h==5].copy()
    f5["fq"] = pd.qcut(f5.r3, 3, labels=["deep","mid","shallow"])
    out["h5 by fall depth"] = f5.groupby("fq").apply(summ)
    out["h5 by depth x vol"] = f5.assign(vq=pd.qcut(f5.vr,2,labels=["light","heavy"])).groupby(["fq","vq"]).apply(summ)
    out["h5 by coin"] = f5.groupby("coin").apply(summ)
    out["h5 by year"] = f5.groupby("year").apply(summ)
    f5["t10"] = np.where(f5.r10<0,"10d down","10d up")
    out["h5 by 10d ret sign"] = f5.groupby("t10").apply(summ)
    # all cc bars by volume tercile (not just falls)
    a5 = cc[cc.h==5].copy(); a5["vq"]=pd.qcut(a5.vr,3,labels=["light","mid","heavy"])
    out["h5 all cc by vol"] = a5.groupby("vq").apply(summ)
    out["h5 rise by vol"] = rise[rise.h==5].assign(vq=lambda x: pd.qcut(x.vr,3,labels=["light","mid","heavy"])).groupby("vq").apply(summ)
    return out

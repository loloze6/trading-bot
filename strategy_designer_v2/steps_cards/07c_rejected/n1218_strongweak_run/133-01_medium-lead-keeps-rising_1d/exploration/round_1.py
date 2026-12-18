def explore(data):
    import numpy as np, pandas as pd
    Ls=[3,7,14,28]; Hs=[3,7,14,28]
    rows=[]
    drift={}
    # first pass: drift per coin per h
    for coin,ws in data["bars"].items():
        for h in Hs:
            rs=[]
            for w,df in ws.items():
                c=df["close"].values
                idx=np.arange(0,len(c)-h,h)
                rs+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(rs) if rs else np.nan
    for coin,ws in data["bars"].items():
        for w,df in ws.items():
            df=df.reset_index(drop=True)
            c=df["close"].astype(float)
            oc=[k for k in df.columns if k.startswith("other_close_")]
            O=df[oc].astype(float)
            feat={}
            for L in Ls:
                own=np.log(c/c.shift(L))
                oth=np.log(O/O.shift(L)).mean(axis=1)
                feat[L]=(own-oth).values
                feat[("mkt",L)]=oth.values
            n=len(df)
            for h in Hs:
                fwd=(c.shift(-h)/c-1).values
                oth_f=np.log(O.shift(-h)/O).mean(axis=1).values
                for i in range(0,n-h,h):
                    r={"coin":coin,"w":w,"h":h,"ts":df["timestamp"].iloc[i],
                       "ex":fwd[i]-drift[(coin,h)],"rel":np.log(1+fwd[i])-oth_f[i],
                       "trend":df["regime_trend"].iloc[i],"agit":df["regime_agitation"].iloc[i],
                       "year":pd.Timestamp(df["timestamp"].iloc[i]).year}
                    for L in Ls:
                        r["lead%d"%L]=feat[L][i]; r["mkt%d"%L]=feat[("mkt",L)][i]
                    rows.append(r)
    D=pd.DataFrame(rows)
    def ct(sub,col):
        s=sub.dropna(subset=[col]); 
        if len(s)<10: return (np.nan,np.nan,len(s))
        m=s[col].mean(); g=(s[col]-m).groupby(s["ts"]).sum(); G=len(g)
        se=np.sqrt(G/(G-1)*(g**2).sum())/len(s)
        return (m,m/se,len(s))
    out={}
    # slope-like: mean of ex * sign(lead) and terciles
    tab=[]
    for L in Ls:
        for h in Hs:
            s=D[D.h==h].dropna(subset=["lead%d"%L,"ex"]).copy()
            q=s["lead%d"%L].rank(pct=True)
            top=s[q>2/3]; bot=s[q<1/3]
            s["ls"]=np.sign(s["lead%d"%L])*s["ex"]
            s["lsr"]=np.sign(s["lead%d"%L])*s["rel"]
            a=ct(top,"ex");b=ct(bot,"ex");c_=ct(s,"ls");d=ct(s,"lsr")
            tab.append({"L":L,"h":h,"top_ex":a[0],"top_t":a[1],"bot_ex":b[0],"bot_t":b[1],
                        "signed_ex":c_[0],"signed_t":c_[1],"signed_rel":d[0],"signed_rel_t":d[1],"n":c_[2]})
    out["lead_by_L_h"]=pd.DataFrame(tab).round(4)
    s=D[(D.h==14)].dropna(subset=["lead14"]).copy()
    s["q"]=pd.qcut(s["lead14"],5,labels=False)
    out["L14h14_quintiles"]=s.groupby("q").agg(lead=("lead14","mean"),ex=("ex","mean"),rel=("rel","mean"),n=("ex","size")).round(4)
    s["sx"]=np.sign(s["lead14"])*s["ex"]
    r=[]
    for (tr,ag),g in s.groupby(["trend","agit"]):
        m,t,n=ct(g,"sx"); r.append({"trend":tr,"agit":ag,"signed_ex":m,"t":t,"n":n,
            "top_ex":g[g.lead14>0]["ex"].mean(),"bot_ex":g[g.lead14<0]["ex"].mean()})
    out["L14h14_regime"]=pd.DataFrame(r).round(4)
    r=[]
    for y,g in s.groupby("year"):
        m,t,n=ct(g,"sx"); r.append({"year":y,"signed_ex":m,"t":t,"n":n})
    out["L14h14_year"]=pd.DataFrame(r).round(4)
    r=[]
    for cn,g in s.groupby("coin"):
        m,t,n=ct(g,"sx"); r.append({"coin":cn,"signed_ex":m,"t":t,"n":n})
    out["L14h14_coin"]=pd.DataFrame(r).round(4)
    return out

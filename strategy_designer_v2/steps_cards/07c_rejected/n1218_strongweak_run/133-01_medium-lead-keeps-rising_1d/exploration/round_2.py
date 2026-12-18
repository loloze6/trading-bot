def explore(data):
    import numpy as np, pandas as pd
    Ls=[3,7,14]; Hs=[3,7,14]
    drift={}
    for coin,ws in data["bars"].items():
        for h in Hs:
            rs=[]
            for w,df in ws.items():
                c=df["close"].values; idx=np.arange(0,len(c)-h,h)
                rs+=list(c[idx+h]/c[idx]-1)
            drift[(coin,h)]=np.mean(rs) if rs else np.nan
    rows=[]
    for coin,ws in data["bars"].items():
        for w,df in ws.items():
            df=df.reset_index(drop=True); c=df["close"].astype(float)
            oc=[k for k in df.columns if k.startswith("other_close_")]
            O=df[oc].astype(float)
            feat={}
            for L in Ls:
                own=np.log(c/c.shift(L)); oth=np.log(O/O.shift(L)).mean(axis=1)
                ld=own-oth
                feat[L]=ld.values
                feat[("z",L)]=((ld-ld.rolling(60,min_periods=20).mean())/ld.rolling(60,min_periods=20).std()).values
            n=len(df)
            for h in Hs:
                fwd=(c.shift(-h)/c-1).values
                oth_f=np.log(O.shift(-h)/O).mean(axis=1).values
                for i in range(0,n-h,h):
                    r={"coin":coin,"h":h,"ts":df["timestamp"].iloc[i],
                       "ex":fwd[i]-drift[(coin,h)],"rel":np.log(1+fwd[i])-oth_f[i],
                       "trend":df["regime_trend"].iloc[i],"agit":df["regime_agitation"].iloc[i]}
                    for L in Ls:
                        r["lead%d"%L]=feat[L][i]; r["z%d"%L]=feat[("z",L)][i]
                    rows.append(r)
    D=pd.DataFrame(rows)
    def ct(s,col):
        s=s.dropna(subset=[col])
        if len(s)<10: return (np.nan,np.nan,len(s),0)
        m=s[col].mean(); g=(s[col]-m).groupby(s["ts"]).sum(); G=len(g)
        se=np.sqrt(G/(G-1)*(g**2).sum())/len(s)
        return (m,m/se,len(s),s["ts"].nunique())
    out={}
    # quintiles with t, for L,h pairs
    tab=[]
    for L in Ls:
        for h in Hs:
            s=D[D.h==h].dropna(subset=["lead%d"%L,"ex"]).copy()
            s["q"]=pd.qcut(s["lead%d"%L],5,labels=False)
            for q in [0,4]:
                g=s[s.q==q]; a=ct(g,"ex"); b=ct(g,"rel")
                tab.append({"L":L,"h":h,"q":q,"lead":g["lead%d"%L].mean(),"ex":a[0],"t_ex":a[1],"rel":b[0],"t_rel":b[1],"n":a[2],"dates":a[3]})
            # graded laggard: among lead<0, -lead weighted ex
            g=s[s["lead%d"%L]<0]; wgt=-g["lead%d"%L]
            sl=np.polyfit(wgt,g["ex"],1)[0]
            tab.append({"L":L,"h":h,"q":"lag_slope","lead":sl,"ex":np.nan,"t_ex":np.nan,"rel":np.polyfit(wgt,g["rel"],1)[0],"t_rel":np.nan,"n":len(g),"dates":g.ts.nunique()})
    out["tails"]=pd.DataFrame(tab).round(4)
    # standardised lead (as the strategy) bottom/top
    tab=[]
    for L in Ls:
        for h in Hs:
            s=D[D.h==h].dropna(subset=["z%d"%L,"ex"]).copy()
            s["q"]=pd.qcut(s["z%d"%L],5,labels=False)
            for q in [0,4]:
                g=s[s.q==q]; a=ct(g,"ex"); b=ct(g,"rel")
                tab.append({"L":L,"h":h,"q":q,"z":g["z%d"%L].mean(),"ex":a[0],"t_ex":a[1],"rel":b[0],"t_rel":b[1],"n":a[2]})
    out["z_tails"]=pd.DataFrame(tab).round(4)
    # laggards L14 h14 bottom 40%, by regime
    s=D[D.h==14].dropna(subset=["lead14","ex"]).copy()
    s["q"]=pd.qcut(s["lead14"],5,labels=False)
    r=[]
    for k,g in s[s.q==0].groupby("trend"):
        a=ct(g,"ex"); r.append({"trend":k,"ex":a[0],"t":a[1],"n":a[2]})
    for k,g in s[s.q==0].groupby("agit"):
        a=ct(g,"ex"); r.append({"agit":k,"ex":a[0],"t":a[1],"n":a[2]})
    out["lag14_regime"]=pd.DataFrame(r).round(4)
    r=[]
    for k,g in s[s.q==0].groupby("coin"):
        a=ct(g,"ex"); r.append({"coin":k,"ex":a[0],"t":a[1],"n":a[2]})
    out["lag14_coin"]=pd.DataFrame(r).round(4)
    return out

def explore(data):
    import pandas as pd, numpy as np
    out = {}
    wo = {f"w{i}":i for i in range(1,40)}
    recs=[]; base=[]
    for coin, wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True); c=b["close"].values; n=len(b)
            r=pd.Series(c).pct_change(); sd=r.rolling(20).std(); sd90=r.rolling(90,min_periods=40).std()
            reg=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")).values
            for i in range(22, n-20):
                if not reg[i]: continue
                fall=r.iloc[i-2]/sd.iloc[i-2]; slide=(c[i]/c[i-2]-1)/(sd.iloc[i]*np.sqrt(2))
                path=c[i+1:i+11]/c[i]-1
                dr=r.iloc[i+1:i+11].values/sd.iloc[i]
                # first day in hold with a rise >= 2 sd: return from that close to i+10
                k=np.where(dr>=2)[0]
                if len(k): kk=k[0]+1; after=-(c[i+10]/c[i+kk]-1) if kk<10 else np.nan; before=-(c[i+kk]/c[i]-1)
                else: after=np.nan; before=np.nan
                recs.append(dict(coin=coin,wn=wo[w],grid=i//10,fall=fall,slide=slide,
                    f5=-(c[i+5]/c[i]-1),f10=-(c[i+10]/c[i]-1),f20=-(c[i+20]/c[i]-1),
                    maxup=path.max(),squeeze=len(k)>0,after_sq=after,before_sq=before,
                    volratio=sd.iloc[i]/sd90.iloc[i]))
    R=pd.DataFrame(recs)
    sig=R[(R.fall<=-2)&(R.slide<0)].drop_duplicates(["coin","wn","grid"])
    nos=R[~((R.fall<=-2)&(R.slide<0))].drop_duplicates(["coin","wn","grid"])
    def t(x):
        x=x.dropna(); return pd.Series(dict(n=len(x),mean=x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>1 else np.nan))
    out["sig_horizons"]=pd.DataFrame({h:t(sig[h]) for h in ["f5","f10","f20"]}).T
    out["base_horizons"]=pd.DataFrame({h:t(nos[h]) for h in ["f5","f10","f20"]}).T
    out["sig_squeeze_share"]=float(sig.squeeze.mean())
    out["sig_after_squeeze"]=t(sig.after_sq)
    out["sig_before_squeeze"]=t(sig.before_sq)
    out["sig_f10_by_squeeze"]=sig.groupby("squeeze")["f10"].agg(["count","mean"])
    out["base_after_squeeze"]=t(nos.after_sq)
    q=pd.qcut(sig.volratio.rank(method="first"),3,labels=["lo","mid","hi"])
    out["sig_by_volratio"]=sig.groupby(q)[["f10","f20","maxup"]].mean().assign(n=sig.groupby(q).size())
    q=pd.qcut(nos.volratio.rank(method="first"),3,labels=["lo","mid","hi"])
    out["base_by_volratio"]=nos.groupby(q)[["f10","f20"]].mean()
    sh=R[R.fall<=-2].drop_duplicates(["coin","wn","grid"])
    q=pd.qcut(sh.fall.rank(method="first"),2,labels=["deep","shallow"])
    out["sharp_by_fall_f20"]=sh.groupby(q)[["f10","f20"]].mean().assign(n=sh.groupby(q).size())
    return out

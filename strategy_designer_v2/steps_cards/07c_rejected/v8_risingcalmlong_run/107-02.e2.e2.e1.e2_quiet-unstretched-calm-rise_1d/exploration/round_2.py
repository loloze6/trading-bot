import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            up=(r>0).astype(float).where(r.notna())
            n=len(b)
            tr=b["regime_trend"] if "regime_trend" in b else pd.Series([None]*n)
            ag=b["regime_agitation"] if "regime_agitation" in b else pd.Series([None]*n)
            fcs=b["forecast"] if "forecast" in b else pd.Series([np.nan]*n)
            for h in (5,10,20):
                for p in range(0,n,h):
                    if p+h>=n: continue
                    f=c.iloc[p+h]/c.iloc[p]-1
                    d=dict(coin=coin,win=w,h=h,pos=p,fwd=f,
                           rc=(tr.iloc[p]=="rising") and (ag.iloc[p]=="calm"),
                           fc=fcs.iloc[p],year=pd.to_datetime(b["timestamp"].iloc[p]).year)
                    if p>=20:
                        d["upshare"]=up.iloc[p-19:p+1].mean()
                        d["ret20"]=c.iloc[p]/c.iloc[p-20]-1
                        v=r.iloc[p-19:p+1].std()
                        d["vol20"]=v
                        d["ret20v"]=d["ret20"]/(v*np.sqrt(20)) if v>0 else np.nan
                    if p>=5:
                        d["ret5"]=c.iloc[p]/c.iloc[p-5]-1
                    if p>=60:
                        v60=r.iloc[p-59:p+1].std()
                        d["volratio"]=d["vol20"]/v60 if v60>0 else np.nan
                    rows.append(d)
    df=pd.DataFrame(rows)
    df["hold"]=df.groupby(["coin","h"])["fwd"].transform("mean")
    df["ex"]=df["fwd"]-df["hold"]
    out={}
    rc=df[df.rc]
    res=[]
    for h in (5,10,20):
        s=rc[rc.h==h]
        for x in ["fc","upshare","ret20","ret20v","vol20","volratio","ret5"]:
            t=s[[x,"ex"]].dropna()
            if len(t)<10 or t[x].std()==0: continue
            lr=stats.linregress(t[x],t["ex"])
            res.append(dict(h=h,x=x,n=len(t),slope=lr.slope,t=lr.slope/lr.stderr,corr=lr.rvalue))
    out["slopes_rising_calm"]=pd.DataFrame(res)
    mv=[]
    for h in (5,10,20):
        t=rc[rc.h==h][["upshare","ret20","ex"]].dropna()
        X=np.column_stack([np.ones(len(t)),t.upshare,t.ret20]);y=t.ex.values
        bta=np.linalg.lstsq(X,y,rcond=None)[0]
        e=y-X@bta;s2=e@e/(len(y)-3);se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
        mv.append(dict(h=h,n=len(t),b_up=bta[1],t_up=bta[1]/se[1],b_ret=bta[2],t_ret=bta[2]/se[2]))
    out["multi_up_ret20"]=pd.DataFrame(mv)
    for h in (10,20):
        s=rc[rc.h==h].dropna(subset=["upshare"]).copy()
        s["q"]=pd.qcut(s.upshare.rank(method="first"),3,labels=["low","mid","high"])
        out[f"upshare_terc_h{h}"]=s.groupby("q").agg(n=("ex","size"),ex=("ex","mean"),fwd=("fwd","mean"),ret20=("ret20","mean"))
        s["q2"]=pd.qcut(s.ret20.rank(method="first"),3,labels=["low","mid","high"])
        out[f"ret20_terc_h{h}"]=s.groupby("q2").agg(n=("ex","size"),ex=("ex","mean"),fwd=("fwd","mean"),up=("upshare","mean"))
        s["q3"]=pd.qcut(s.volratio.rank(method="first"),3,labels=["low","mid","high"]) if s.volratio.notna().sum()>10 else "na"
        out[f"volratio_terc_h{h}"]=s.groupby("q3").agg(n=("ex","size"),ex=("ex","mean"),fwd=("fwd","mean"))
    s=rc[rc.h==20]
    out["by_coin_h20"]=s.groupby("coin").agg(n=("ex","size"),ex=("ex","mean"),fwd=("fwd","mean"))
    out["by_year_h20"]=s.groupby("year").agg(n=("ex","size"),ex=("ex","mean"),fwd=("fwd","mean"))
    out["all_vs_rc_h20"]=df[df.h==20].groupby("rc").agg(n=("ex","size"),fwd=("fwd","mean"),ex=("ex","mean"))
    return out

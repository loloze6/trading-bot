import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    drift={}
    for coin,wins in data["bars"].items():
        for H in (6,18,36):
            rs=[]
            for w,b in wins.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-H,H)
                rs+=list(c[idx+H]/c[idx]-1)
            drift[(coin,H)]=np.mean(rs) if rs else np.nan
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; n=len(c)
            up=np.r_[False, c[1:]>c[:-1]]
            dn=np.r_[False, c[1:]<c[:-1]]
            run=np.zeros(n,int); gain=np.zeros(n)
            r=0
            for i in range(n):
                if up[i]: r+=1
                else: r=0
                run[i]=r
            inprof=(b["regime"]!="chop").values
            ts=pd.to_datetime(b["timestamp"])
            for i in range(1,n):
                if dn[i] and run[i-1]>=1:
                    L=run[i-1]
                    g=c[i-1]/c[i-1-L]-1
                    d=dict(coin=coin,w=w,i=i,L=L,gain=g,prof=inprof[i],year=ts[i].year,day=ts[i].normalize())
                    for H in (6,18,36):
                        if i+H<n: d["f%d"%H]=c[i+H]/c[i]-1-drift[(coin,H)]
                    rows.append(d)
    df=pd.DataFrame(rows)
    out={}
    def summ(g,col):
        g=g.dropna(subset=[col])
        # one per grid cell
        H=int(col[1:])
        g=g.assign(cell=g["i"]//H).groupby(["coin","w","cell"]).first().reset_index()
        x=g[col]
        return pd.Series(dict(n=len(x),mean=x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
    df["Lb"]=pd.cut(df["L"],[0,1,2,3,5,8,40]).astype(str)
    for col in ("f6","f18","f36"):
        out["byL_prof_"+col]=df.groupby(["prof","Lb"]).apply(lambda g:summ(g,col)).unstack()
    s=df[df.L>=3]
    out["L>=3_coin_f18"]=s.groupby(["coin","prof"]).apply(lambda g:summ(g,"f18")).unstack()
    out["L>=3_year_f18"]=s.groupby(["year"]).apply(lambda g:summ(g,"f18"))
    df["gq"]=df.groupby("Lb")["gain"].transform(lambda x: pd.qcut(x.rank(method="first"),3,labels=False) if len(x)>=3 else 0)
    out["L_by_gainTercile_f18"]=df.groupby(["Lb","gq"]).apply(lambda g:summ(g,"f18"))["mean"].unstack()
    return out

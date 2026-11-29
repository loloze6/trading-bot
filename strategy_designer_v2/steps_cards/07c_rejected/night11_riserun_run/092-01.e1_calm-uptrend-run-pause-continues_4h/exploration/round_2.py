import numpy as np, pandas as pd

def explore(data):
    rows=[]; drift={}
    for coin,wins in data["bars"].items():
        for H in (18,36):
            rs=[]
            for w,b in wins.items():
                c=b["close"].values; idx=np.arange(0,len(c)-H,H)
                rs+=list(c[idx+H]/c[idx]-1)
            drift[(coin,H)]=np.mean(rs); drift[(coin,'sd',H)]=np.std(rs,ddof=1)
        for w,b in wins.items():
            b=b.reset_index(drop=True); c=b["close"].values; n=len(c)
            run=np.zeros(n,int); r=0
            for i in range(1,n):
                r = r+1 if c[i]>c[i-1] else 0; run[i]=r
            prof=(b["regime"]!="chop").values
            ts=pd.to_datetime(b["timestamp"])
            for i in range(1,n):
                if c[i]<c[i-1] and run[i-1]>=1:
                    L=run[i-1]; g=c[i-1]/c[i-1-L]-1
                    d=dict(coin=coin,w=w,i=i,L=L,gain=g,prof=prof[i],day=ts[i].normalize(),wn=int(w[1:]))
                    for H in (18,36):
                        if i+H<n: d["f%d"%H]=c[i+H]/c[i]-1-drift[(coin,H)]; d["z%d"%H]=d["f%d"%H]/drift[(coin,'sd',H)]
                    rows.append(d)
    df=pd.DataFrame(rows)
    def grid(g,H):
        g=g.dropna(subset=["f%d"%H]); g=g.assign(cell=g["i"]//H)
        return g.sort_values("L",ascending=False).groupby(["coin","w","cell"]).first().reset_index()
    def dayt(x,day):
        dev=(x-x.mean()); s=dev.groupby(day).sum(); D=len(s)
        se=np.sqrt((s**2).sum()*D/(D-1))/len(x); return x.mean()/se, D
    out={}
    res=[]
    for H in (18,36):
        for p in (True,False,"all"):
            for lo in (4,5,6):
                s=df if p=="all" else df[df.prof==p]
                g=grid(s[s.L>=lo],H)
                t,D=dayt(g["f%d"%H],g["day"])
                res.append(dict(H=H,prof=str(p),Lmin=lo,n=len(g),days=D,mean=g["f%d"%H].mean(),strength=g["z%d"%H].mean(),t_day=t))
    out["long_runs"]=pd.DataFrame(res)
    g=grid(df[df.L>=1],18)
    X=np.c_[np.ones(len(g)),(g.L-g.L.mean())/g.L.std(),(g.gain.abs()-g.gain.abs().mean())/g.gain.abs().std()]
    beta,*_=np.linalg.lstsq(X,g.f18.values,rcond=None)
    e=g.f18.values-X@beta; cov=np.linalg.inv(X.T@X)*(e@e/(len(e)-3))
    out["reg_f18_L_gain"]=pd.Series(dict(b_L=beta[1],t_L=beta[1]/np.sqrt(cov[1,1]),b_gain=beta[2],t_gain=beta[2]/np.sqrt(cov[2,2]),n=len(g)))
    g=grid(df[df.L>=4],18)
    g["wg"]=pd.cut(g.wn,[0,6,12,18]).astype(str)
    out["L>=4_f18_by_windowthird"]=g.groupby(["wg","prof"])["f18"].agg(["count","mean"]).unstack()
    out["L>=4_f18_by_coin"]=g.groupby("coin")["f18"].agg(["count","mean"])
    return out

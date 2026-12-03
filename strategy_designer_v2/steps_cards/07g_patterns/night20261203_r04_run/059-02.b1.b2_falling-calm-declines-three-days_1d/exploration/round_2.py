def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; r=c.pct_change()
            vol=r.rolling(30,min_periods=15).std()
            reg=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")).astype(int)
            run=reg.groupby((reg!=reg.shift()).cumsum()).cumcount()+1
            f=pd.DataFrame({"coin":coin,"win":w,"fc":b["forecast"],"reg":reg.astype(bool),
              "age":np.where(reg==1,run,np.nan),
              "r14z":(c/c.shift(14)-1)/vol,"r7z":(c/c.shift(7)-1)/vol,
              "pos":np.arange(len(b)),"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
              "wd":pd.to_datetime(b["timestamp"]).dt.weekday})
            for h in [1,3,5,10]:
                f["f%d"%h]=c.shift(-h)/c-1
            f["bookr"]=b["postRebalance_total_value"].pct_change().shift(-1)
            rows.append(f)
    A=pd.concat(rows)
    out={}
    def tst(x,days):
        g=pd.DataFrame({"x":x,"d":days}).dropna()
        m=g.x.mean(); dev=g.groupby("d")["x"].apply(lambda s:(s-m).sum())
        se=np.sqrt((dev**2).sum())/len(g)
        return len(g),100*m,(m/se if se>0 else np.nan)
    res=[]
    for h in [1,3,5,10]:
        allm={}
        for coin in A.coin.unique():
            s=[]
            for w in A[A.coin==coin].win.unique():
                d=A[(A.coin==coin)&(A.win==w)]
                s+=list(d[d.pos%h==0]["f%d"%h].dropna())
            allm[coin]=np.mean(s) if s else np.nan
        D=A[A.reg&(A.pos%h==0)].copy()
        D["ex"]=-(D["f%d"%h]-D.coin.map(allm))
        D=D[D.ex.notna()]
        n,m,t=tst(D.ex,D.day); res.append(("all",h,n,m,t))
        D["deep"]=pd.qcut(D.fc.rank(method="first"),3,labels=["deep","mid","shallow"])
        for q,g in D.groupby("deep"):
            n,m,t=tst(g.ex,g.day); res.append((str(q),h,n,m,t))
        D["agebin"]=pd.cut(D.age,[0,20,60,120,10000],labels=["<=20","21-60","61-120",">120"])
        for q,g in D.groupby("agebin"):
            n,m,t=tst(g.ex,g.day); res.append(("age"+str(q),h,n,m,t))
        if h==3:
            D["r7q"]=pd.qcut(D.r7z.rank(method="first"),3,labels=["fell7","mid7","rose7"])
            for q,g in D.groupby("r7q"):
                n,m,t=tst(g.ex,g.day); res.append((str(q),h,n,m,t))
    out["by_horizon"]=pd.DataFrame(res,columns=["group","h","n","mean%","t"])
    # book's largest gains/losses: what precedes
    R=A[A.reg & A.bookr.notna()].copy()
    R["bq"]=pd.qcut(R.bookr.rank(method="first"),10,labels=False)
    out["book_deciles_context"]=R.groupby("bq")[["bookr","fc","r7z","r14z","age"]].mean()
    return out

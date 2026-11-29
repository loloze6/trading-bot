def explore(data):
    import numpy as np, pandas as pd
    H=18
    drift={}
    for coin,ws in data["bars"].items():
        rets=[]
        for w,b in ws.items():
            c=b["close"].values
            idx=np.arange(0,len(c)-H,H)
            rets+=list(c[idx+H]/c[idx]-1)
        drift[coin]=np.mean(rets)
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; n=len(c)
            up=np.r_[False,c[1:]>c[:-1]]; dn=np.r_[False,c[1:]<c[:-1]]
            runlen=np.zeros(n,int); r=0
            for i in range(n):
                if dn[i]: runlen[i]=r
                r=r+1 if up[i] else 0
            lr=np.r_[np.nan,np.log(c[1:]/c[:-1])]
            vol=pd.Series(lr).rolling(20).std().values
            tr=np.r_[np.full(360,np.nan),c[360:]/c[:-360]-1] if n>360 else np.full(n,np.nan)
            f=b["forecast"].fillna(0).values
            seen=set()
            for i in range(n-H):
                if dn[i] and runlen[i]>=2:
                    cell=i//H
                    if cell in seen: continue
                    seen.add(cell)
                    ts=pd.Timestamp(b["timestamp"].iloc[i])
                    rows.append(dict(coin=coin,w=w,year=ts.year,day=str(ts.date()),insig=f[i]>0,run=runlen[i],
                        depth=-lr[i]/vol[i] if vol[i]>0 else np.nan,
                        gain=c[i-1]/c[i-1-runlen[i]]-1,trend=tr[i],
                        u=c[i+H]/c[i]-1-drift[coin],
                        u36=(c[i+36]/c[i]-1-2*drift[coin]) if i+36<n else np.nan))
    d=pd.DataFrame(rows)
    def summ(g,col="u"):
        g=g.dropna(subset=[col]); x=g[col]
        ds=g.groupby("day")[col].apply(lambda s:(s-x.mean()).sum())
        G=len(ds); se=np.sqrt((ds**2).sum()*G/(G-1))/len(x) if G>1 else np.nan
        return pd.Series(dict(n=len(x),days=G,mean=x.mean(),t=x.mean()/se))
    d["runb"]=pd.cut(d.run,[1,2,3,5,30])
    d["long"]=d.run>=4
    d["tb"]=pd.cut(d.trend,[-10,-0.1,0.1,10],labels=["falling","choppy","rising"])
    out={}
    out["all_by_run"]=d.groupby("runb").apply(summ)
    out["all_by_run_36"]=d.groupby("runb").apply(lambda g:summ(g,"u36"))
    out["long_by_trend"]=d[d.long].groupby("tb").apply(summ)
    out["short_by_trend"]=d[~d.long].groupby("tb").apply(summ)
    out["long_by_coin"]=d[d.long].groupby("coin").apply(summ)
    out["long_by_year"]=d[d.long].groupby("year").apply(summ)
    # run grading net of gain: regress u on run and gain size (rank)
    from scipy import stats
    x=d.dropna(subset=["u","gain","depth"])
    X=np.c_[np.ones(len(x)),np.log(x.run),np.log(1+x.gain.clip(lower=-0.5)),x.depth]
    beta,_,_,_=np.linalg.lstsq(X,x.u.values,rcond=None)
    res=x.u.values-X@beta
    sig2=(res**2).sum()/(len(x)-4); cov=sig2*np.linalg.inv(X.T@X)
    out["ols_u_on_logrun_loggain_depth"]=pd.DataFrame({"beta":beta,"t":beta/np.sqrt(np.diag(cov))},index=["const","logrun","loggain","depth"])
    x["gq"]=pd.qcut(x.gain,3,labels=False)
    out["long_minus_short_by_gainterc"]=x.groupby("gq").apply(lambda g:pd.Series(dict(nl=(g.run>=4).sum(),ml=g[g.run>=4].u.mean(),ms=g[g.run<4].u.mean(),t=stats.ttest_ind(g[g.run>=4].u,g[g.run<4].u,equal_var=False).statistic)))
    return out

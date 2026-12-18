def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]; base=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            vol=r.rolling(20).std().shift(1)
            z=r/vol
            ra=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            n=len(b)
            fw={h:c.shift(-h)/c-1 for h in (2,5,10,20)}
            # baseline: non-overlapping 10-bar grid in regime
            for i in range(0,n,10):
                if ra.iloc[i] and not np.isnan(fw[10].iloc[i]):
                    base.append((coin,w,fw[10].iloc[i]))
            for t in range(3,n):
                zz=z.iloc[t-2]
                if np.isnan(zz) or zz>-1.5 or not ra.iloc[t]: continue
                fall=c.iloc[t-3]-c.iloc[t-2]
                if fall<=0: continue
                rec=(c.iloc[t]-c.iloc[t-2])/fall
                d=dict(coin=coin,w=w,t=t,z=zz,rec=rec,vol=vol.iloc[t-2])
                for h in fw: d["f%d"%h]=fw[h].iloc[t]
                rows.append(d)
    df=pd.DataFrame(rows)
    # drop overlapping per coin/window within 10 bars
    keep=[];last={}
    for i,rw in df.sort_values(["coin","w","t"]).iterrows():
        k=(rw.coin,rw.w)
        if k in last and rw.t-last[k]<10: continue
        last[k]=rw.t; keep.append(i)
    df=df.loc[keep]
    bdf=pd.DataFrame(base,columns=["coin","w","f10"])
    out={}
    out["baseline_10d_in_regime"]=pd.Series({"n":len(bdf),"mean":bdf.f10.mean(),"t":stats.ttest_1samp(bdf.f10,0).statistic})
    def summ(d):
        res={}
        for h in (2,5,10,20):
            x=d["f%d"%h].dropna()
            res["f%d_mean"%h]=x.mean(); res["f%d_t"%h]=stats.ttest_1samp(x,0).statistic if len(x)>2 else np.nan
        res["n"]=len(d); return pd.Series(res)
    for thr in (-1.5,-2.0):
        d=df[df.z<=thr]
        d=d.assign(recb=pd.cut(d.rec,[-np.inf,0,0.33,0.66,np.inf],labels=["neg","low","mid","high"]))
        out["by_recovery_z<=%s"%thr]=d.groupby("recb").apply(summ)
        sl={}
        for h in (2,5,10,20):
            x=d[["rec","f%d"%h]].dropna()
            lr=stats.linregress(x.rec,x["f%d"%h]); sl[h]=(lr.slope,lr.slope/lr.stderr,len(x))
        out["slope_ret_on_rec_z<=%s"%thr]=pd.DataFrame(sl,index=["slope","t","n"]).T
    d=df[df.z<=-1.5]
    out["by_coin"]=d.groupby("coin").apply(summ)[["n","f10_mean","f10_t","f5_mean"]]
    d=d.assign(zb=pd.qcut(d.z,3,labels=["deep","mid","shallow"]))
    out["by_fall_depth"]=d.groupby("zb").apply(summ)
    d=d.assign(vb=pd.qcut(d.vol,2,labels=["lowvol","highvol"]))
    out["by_vol"]=d.groupby("vb").apply(summ)
    return out

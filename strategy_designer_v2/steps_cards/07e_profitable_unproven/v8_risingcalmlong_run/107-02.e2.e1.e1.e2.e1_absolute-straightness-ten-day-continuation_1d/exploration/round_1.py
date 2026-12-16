def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars=data["bars"]; trades=data["trades"]
    rows=[]; cases=[]
    for c in bars:
        allc=[]
        for w,b in bars[c].items():
            b=b.reset_index(drop=True).copy()
            cl=b["close"].values
            b["r1"]=pd.Series(cl).shift(-1)/cl-1
            allc.append(b["r1"].dropna())
        mu=pd.concat(allc).mean()
        for w,b in bars[c].items():
            b=b.reset_index(drop=True).copy()
            cl=pd.Series(b["close"].values)
            b["r1"]=cl.shift(-1)/cl-1
            reg=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            pos=b["postRebalance_current_allocation"].fillna(0)
            d=pd.DataFrame({"coin":c,"w":w,"year":pd.to_datetime(b["timestamp"]).dt.year,
                "reg":reg,"pos":pos,"r1":b["r1"],"gain":pos*b["r1"],"mkt":pos*mu})
            rows.append(d[reg & d.r1.notna()])
            dc=cl.diff().abs()
            er=(cl-cl.shift(10)).abs()/dc.rolling(10).sum()
            r10=cl/cl.shift(10)-1
            upshare=(cl.diff()>0).astype(float).rolling(10).mean()
            maxup=cl.pct_change().rolling(10).max()
            for h in [1,3,5,10,20]:
                fw=cl.shift(-h)/cl-1
                idx=np.arange(0,len(b),h)
                for i in idx:
                    if reg[i] and pd.notna(fw[i]) and pd.notna(er[i]):
                        cases.append(dict(coin=c,w=w,h=h,er=er[i],r10=r10[i],up=upshare[i],mx=maxup[i],fw=fw[i]))
    D=pd.concat(rows)
    daily=D.groupby(["w",D.index]) # not by date; use per coin anyway
    out={}
    out["overall"]=pd.Series({"n_coindays":len(D),"inpos_share":(D.pos!=0).mean(),"mean_gain_bps":D.gain.mean()*1e4,
        "mkt_part_bps":D.mkt.mean()*1e4,"timing_bps":(D.gain-D.mkt).mean()*1e4,
        "hold_mean_bps":D.r1.mean()*1e4,"t_gain":stats.ttest_1samp(D.gain,0).statistic})
    g=D.groupby("coin").agg(n=("gain","size"),sum_gain=("gain","sum"),mean_bps=("gain",lambda x:x.mean()*1e4),
        mkt_bps=("mkt",lambda x:x.mean()*1e4),hold_bps=("r1",lambda x:x.mean()*1e4))
    g["share_of_total"]=g.sum_gain/g.sum_gain.sum(); out["by_coin"]=g
    gw=D.groupby("w").agg(n=("gain","size"),sum_gain=("gain","sum"),hold_sum=("r1","sum"))
    gw["share"]=gw.sum_gain/gw.sum_gain.sum(); out["by_window"]=gw
    gy=D.groupby("year").agg(n=("gain","size"),sum_gain=("gain","sum"),hold_mean_bps=("r1",lambda x:x.mean()*1e4),gain_bps=("gain",lambda x:x.mean()*1e4))
    out["by_year"]=gy
    s=np.sort(D.gain.values)[::-1]
    out["top_days_share"]=pd.Series({"top10":s[:10].sum()/s.sum(),"top30":s[:30].sum()/s.sum(),"top100":s[:100].sum()/s.sum()})
    C=pd.DataFrame(cases)
    C["exc"]=C.fw-C.groupby(["coin","h"]).fw.transform("mean")
    res=[]
    for h in [1,3,5,10,20]:
        for sub,name in [(C[(C.h==h)&(C.r10>0)],"r10>0"),(C[(C.h==h)&(C.r10<=0)],"r10<=0"),(C[C.h==h],"all")]:
            if len(sub)<10: continue
            for v in ["er","r10","up","mx"]:
                sl=stats.linregress(sub[v],sub.exc)
                res.append(dict(h=h,set=name,var=v,n=len(sub),slope=sl.slope,t=sl.slope/sl.stderr,mean_exc=sub.exc.mean()))
    out["horizon_reg"]=pd.DataFrame(res).set_index(["h","set","var"])
    # multivariate at h=10, r10>0
    for h in [5,10,20]:
        sub=C[(C.h==h)&(C.r10>0)].dropna()
        X=np.column_stack([np.ones(len(sub)),(sub.er-sub.er.mean())/sub.er.std(),(sub.r10-sub.r10.mean())/sub.r10.std(),(sub.up-sub.up.mean())/sub.up.std()])
        beta,_,_,_=np.linalg.lstsq(X,sub.exc.values,rcond=None)
        resid=sub.exc.values-X@beta; s2=resid@resid/(len(sub)-4)
        se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
        out[f"multi_h{h}"]=pd.DataFrame({"beta":beta,"t":beta/se},index=["const","er","r10","upshare"])
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        hold=[]
        for w,b in ws.items():
            c=b["close"].values
            for i in range(0,len(c)-10,10): hold.append(c[i+10]/c[i]-1)
        hm=np.mean(hold) if hold else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True); c=b["close"]; r=c.pct_change()
            z=(c/c.shift(2)-1)/(r.rolling(30).std()*np.sqrt(2))
            n=len(b)
            for i in range(n-10):
                if pd.isna(z[i]): continue
                rows.append(dict(coin=coin,w=w,i=i,grid=(i%10==0),z=z[i],tr=b["regime_trend"][i],ag=b["regime_agitation"][i],
                                 fc=b["forecast"][i],ex=c[i+10]/c[i]-1-hm,yr=pd.to_datetime(b["timestamp"][i]).year))
    d=pd.DataFrame(rows)
    out={}
    d["reg"]=d.tr+"_"+d.ag
    def s(g):
        return pd.Series(dict(n=len(g),ex=g.ex.mean(),t_naive=stats.ttest_1samp(g.ex,0).statistic if len(g)>2 else np.nan))
    f=d[d.z<0]
    out["fall_allbars_by_regime"]=f.groupby("reg").apply(s).round(4)
    ca=d[(d.reg=="choppy_agitated")]
    out["ca_days_per_coin"]=ca.groupby("coin").size()
    caf=ca[ca.fc>0]
    out["ca_fc_pos_allbars_by_coin"]=caf.groupby("coin").apply(s).round(4)
    out["ca_fc_pos_allbars_by_window"]=caf.groupby("w").apply(s).round(4)
    out["ca_fc_pos_grid"]=s(caf[caf.grid]).round(4)
    caf=caf.assign(q=pd.qcut(caf.fc,3,labels=["low","mid","high"]))
    out["ca_fc_pos_by_tercile"]=caf.groupby("q").apply(s).round(4)
    # rises in CA, reversal sign
    car=ca[ca.z>0].assign(rev=lambda x:-x.ex)
    out["ca_rise_allbars_rev"]=pd.Series(dict(n=len(car),rev=car.rev.mean(),t_naive=stats.ttest_1samp(car.rev,0).statistic)).round(4)
    out["regime_share_all_coin_days"]=d.reg.value_counts(normalize=True).round(3)
    return out

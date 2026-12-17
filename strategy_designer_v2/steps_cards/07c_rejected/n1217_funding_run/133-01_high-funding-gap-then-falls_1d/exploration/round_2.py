def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            lh=b["debug_info.components.funding_gap.last_history_value"] if "debug_info.components.funding_gap.last_history_value" in b else pd.Series(np.nan,index=b.index)
            fr=b["funding_rate"].values
            for h in [3,7,10,14,21]:
                for i in range(0,len(b)-h,h):
                    rows.append(dict(coin=coin,w=w,h=h,ret=c[i+h]/c[i]-1,gap=-lh.iloc[i],fund=fr[i],
                        trend=b["regime_trend"].iloc[i],agit=b["regime_agitation"].iloc[i],
                        past7=(c[i]/c[i-7]-1 if i>=7 else np.nan),day=str(b["timestamp"].iloc[i])[:10]))
    d=pd.DataFrame(rows)
    d["ex"]=d["ret"]-d.groupby(["coin","h"])["ret"].transform("mean")
    sd=d.groupby(["coin","h"])["ret"].transform("std")
    d["exs"]=d["ex"]/sd
    def dct(x,val):
        # day-clustered t of mean of val
        dev=x[val]-x[val].mean()
        s=dev.groupby(x["day"]).sum()
        G=len(s); n=len(x)
        se=np.sqrt((s**2).sum()*G/(G-1))/n
        return x[val].mean()/se, G
    out={}
    res=[]
    for h,g in d.dropna(subset=["gap"]).groupby("h"):
        gz=g.copy()
        gz["z"]=gz.groupby("coin")["gap"].transform(lambda v:(v-v.mean())/v.std())
        gz["sig"]=np.sign(gz["gap"])*gz["exs"]  # continuation, both sides
        gz["sigw"]=gz["gap"].clip(-20,20)/10*gz["ex"]
        up=gz[gz.gap>0]; dn=gz[gz.gap<0]
        t_all,G=dct(gz,"sig"); 
        res.append(dict(h=h,n=len(gz),days=G,cont_mean_std=gz.sig.mean(),cont_t=t_all,
            up_ex=up.ex.mean(),up_t=dct(up,"ex")[0],up_n=len(up),dn_ex=dn.ex.mean(),dn_t=dct(dn,"ex")[0],dn_n=len(dn),
            graded_mean=gz.sigw.mean(),graded_t=dct(gz,"sigw")[0]))
    out["continuation_by_h"]=pd.DataFrame(res)
    g=d[(d.h==7)].dropna(subset=["gap","past7"]).copy()
    # partial: does gap add beyond past 7d return?
    X=np.column_stack([np.ones(len(g)),g.gap.clip(-20,20),g.past7.clip(-0.5,0.5)])
    beta,*_=np.linalg.lstsq(X,g.ex.values,rcond=None)
    r=g.ex.values-X@beta; s2=(r**2).sum()/(len(g)-3)
    se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
    out["h7_ols_gap_past7"]=pd.DataFrame(dict(beta=beta,t=beta/se),index=["const","gap","past7"])
    g7=d[d.h==7].dropna(subset=["gap"]).copy()
    g7["sig"]=np.sign(g7.gap)*g7.ex
    out["h7_cont_by_window"]=g7.groupby("w").apply(lambda x: pd.Series(dict(n=len(x),mean=x.sig.mean(),t=dct(x,"sig")[0])))
    out["h7_cont_by_coin"]=g7.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x),mean=x.sig.mean(),share_pos=(x.sig>0).mean())))
    out["h7_cont_by_trend"]=g7.groupby("trend").apply(lambda x: pd.Series(dict(n=len(x),mean=x.sig.mean(),t=dct(x,"sig")[0] if len(x)>5 else np.nan)))
    out["h7_cont_by_agit"]=g7.groupby("agit").apply(lambda x: pd.Series(dict(n=len(x),mean=x.sig.mean(),t=dct(x,"sig")[0] if len(x)>5 else np.nan)))
    g21=d[d.h==21].dropna(subset=["fund"]).copy()
    g21["q"]=pd.qcut(g21.fund.rank(method="first"),5,labels=False)
    out["h21_fund_q5_by_window"]=g21[g21.q==4].groupby("w")["ex"].agg(["count","mean","median"])
    out["h21_fund_q5_by_coin"]=g21[g21.q==4].groupby("coin")["ex"].agg(["count","mean","median"])
    return out

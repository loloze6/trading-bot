def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    coinmean2={};coinmean5={}
    for coin,ws in data["bars"].items():
        a=[];b5=[]
        for w,b in ws.items():
            c=b["close"].values
            a+= [c[i+2]/c[i]-1 for i in range(0,len(c)-2,2)]
            b5+=[c[i+5]/c[i]-1 for i in range(0,len(c)-5,5)]
        coinmean2[coin]=np.mean(a) if a else 0; coinmean5[coin]=np.mean(b5) if b5 else 0
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            v=b["volume"].astype(float); c=b["close"].astype(float)
            m20=v.rolling(20).mean()
            below=(v<m20).astype(int)
            run=below.groupby((below==0).cumsum()).cumsum()
            # thinness of the run: mean log ratio over the run
            lr=np.log(v/m20)
            r5=lr.rolling(5).mean()
            ret_run=c/c.shift(5)-1
            ts=pd.to_datetime(b["timestamp"])
            rc=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            n=len(b)
            pos=b["postRebalance_current_allocation"].astype(float)
            pv=b["postRebalance_total_value"].astype(float)
            df=pd.DataFrame(dict(coin=coin,w=w,g2=(np.arange(n)%2==0),g5=(np.arange(n)%5==0),rc=rc,run=run,r5=r5,ret5=ret_run,
                f2=c.shift(-2)/c-1,f5=c.shift(-5)/c-1,wd=ts.dt.weekday,yr=ts.dt.year,pos=pos,
                gross=pos*(c.shift(-1)/c-1),bret=pv.shift(-1)/pv-1, turn=(pos-pos.shift(1)).abs()))
            df["x2"]=-(df.f2-coinmean2[coin]); df["x5"]=-(df.f5-coinmean5[coin])
            rows.append(df)
    d=pd.concat(rows)
    out={}
    def summ(x):
        x=x.dropna(); 
        return pd.Series(dict(n=len(x),mean=x.mean(),t=x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan))
    r2=d[d.rc&d.g2].dropna(subset=["x2"])
    r5=d[d.rc&d.g5].dropna(subset=["x5"])
    out["slope_x2_run_capped20"]=stats.linregress(r2.run.clip(upper=20),r2.x2)._asdict()
    out["spearman_x2_run"]=stats.spearmanr(r2.run,r2.x2).correlation
    r2["rb"]=pd.cut(r2.run,[-1,0,2,5,100])
    out["x2_run_by_year"]=r2.groupby(["yr","rb"]).x2.mean().unstack()
    r5["rb"]=pd.cut(r5.run,[-1,0,2,5,100])
    out["x5_by_run"]=r5.groupby("rb").x5.apply(summ).unstack()
    out["x5_by_r5thin_q"]=r5.groupby(pd.qcut(r5.r5,5,labels=False)).x5.apply(summ).unstack()
    out["x2_by_r5thin_q"]=r2.groupby(pd.qcut(r2.r5,5,labels=False)).x2.apply(summ).unstack()
    # thin run after a rise vs after flat
    sub=r2[r2.run>=2]
    out["x2_run2plus_by_ret5_q"]=sub.groupby(pd.qcut(sub.ret5,3,labels=False)).x2.apply(summ).unstack()
    # monday robustness
    mon=r2[r2.wd==0]
    out["monday_by_year"]=mon.groupby("yr").x2.apply(summ).unstack()
    out["monday_by_coin"]=mon.groupby("coin").x2.apply(summ).unstack()
    # book decomposition on rc days
    rcd=d[d.rc]
    out["book_gross_mean_per_bar"]=rcd.gross.mean()
    out["book_net_mean_per_bar"]=rcd.bret.mean()
    out["turnover_per_bar"]=rcd.turn.mean()
    out["mean_abs_pos_when_held"]=rcd.pos[rcd.pos!=0].abs().mean()
    return out

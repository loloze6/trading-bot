def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            vol=r.rolling(20).std().shift(1)
            z=r/vol
            ra=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            n=len(b)
            yr=pd.to_datetime(b["timestamp"]).dt.year
            f10=c.shift(-10)/c-1; f5=c.shift(-5)/c-1; f20=c.shift(-20)/c-1
            for i in range(0,n,10):  # one grid per window
                if not ra.iloc[i] or np.isnan(z.iloc[i]) or np.isnan(f10.iloc[i]): continue
                # worst daily z within last 3 days (fall situation at 0..2 days back)
                zmin=np.nanmin(z.iloc[max(0,i-2):i+1].values)
                r3=c.iloc[i]/c.iloc[max(0,i-3)]-1
                rows.append(dict(coin=coin,w=w,yr=yr.iloc[i],z0=z.iloc[i],zmin3=zmin,r3s=r3/vol.iloc[i],
                                 f5=f5.iloc[i],f10=f10.iloc[i],f20=f20.iloc[i]))
    df=pd.DataFrame(rows)
    out={}
    mu=df.f10.mean()
    out["grid_n_mean"]=pd.Series({"n":len(df),"mean_f10":mu,"mean_f5":df.f5.mean(),"mean_f20":df.f20.dropna().mean()})
    sl={}
    for x in ("z0","zmin3","r3s"):
        for h in ("f5","f10","f20"):
            d=df[[x,h]].dropna(); lr=stats.linregress(d[x],d[h])
            sl[x+"_"+h]=(lr.slope,lr.slope/lr.stderr,len(d))
    out["slopes_ret_on_fall"]=pd.DataFrame(sl,index=["slope","t","n"]).T
    df["zb"]=pd.cut(df.zmin3,[-np.inf,-2,-1,0,np.inf],labels=["<=-2","-2..-1","-1..0",">0"])
    out["by_worst_z_last3d"]=df.groupby("zb").agg(n=("f10","size"),f5=("f5","mean"),f10=("f10","mean"),f20=("f20","mean"),
                                               share_up=("f10",lambda s:(s>0).mean()))
    df["rb"]=pd.qcut(df.r3s,4,labels=["q1low","q2","q3","q4high"])
    out["by_3d_return_quartile"]=df.groupby("rb").agg(n=("f10","size"),f10=("f10","mean"),f5=("f5","mean"),share_up=("f10",lambda s:(s>0).mean()))
    a=df[df.zmin3<=-1.5].f10; bb=df[df.zmin3>-1.5].f10
    out["fall_vs_rest_welch"]=pd.Series({"n_fall":len(a),"n_rest":len(bb),"mean_fall":a.mean(),"mean_rest":bb.mean(),
                                         "t":stats.ttest_ind(a,bb,equal_var=False).statistic})
    df["fall"]=df.zmin3<=-1.5
    out["by_year_fall"]=df.groupby(["yr","fall"]).f10.agg(["size","mean"]).unstack()
    out["by_coin_fall"]=df.groupby(["coin","fall"]).f10.agg(["size","mean"]).unstack()
    return out

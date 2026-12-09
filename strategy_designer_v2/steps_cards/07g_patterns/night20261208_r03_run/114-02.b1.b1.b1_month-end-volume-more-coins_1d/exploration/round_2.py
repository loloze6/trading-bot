def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"],utc=True)
            c=b["close"].astype(float); v=b["volume"].astype(float)
            r1=c.pct_change()
            sd=r1.rolling(60,min_periods=30).std()
            z=r1/sd.shift(1)
            lagv=pd.concat([v.shift(7*k) for k in range(1,13)],axis=1).mean(axis=1)
            vr=np.log(v/lagv)
            dtm=ts.dt.days_in_month-ts.dt.day
            df=pd.DataFrame({"coin":coin,"w":w,"date":ts.dt.floor("D"),"year":ts.dt.year,
                "n1":c.shift(-1)/c-1,"n2":c.shift(-2)/c-1,"n3":c.shift(-3)/c-1,"n4":c.shift(-4)/c-1,
                "z":z,"vr":vr,"dom":ts.dt.day,"dtm":dtm,"pos":np.arange(len(b)),
                "trend":b["regime_trend"].astype(str),"agit":b["regime_agitation"].astype(str),"sd":sd})
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    dr={h:D.loc[D["pos"]%h==0,f"n{h}"].mean() for h in [1,2,3,4]}
    D["zq"]=pd.qcut(D["z"],5,labels=False)
    def stat(x,col,h):
        d=(x.groupby("date")[col].mean()-dr[h]).dropna()
        if len(d)<3: return dict(mean_bps=np.nan,t=np.nan,days=len(d),cases=len(x))
        return dict(mean_bps=d.mean()*1e4,t=d.mean()/(d.std(ddof=1)/np.sqrt(len(d))),days=len(d),cases=len(x))
    res={}
    A=D[D["agit"]=="agitated"]
    # horizons on own grid, bottom quintile agitated
    out={}
    for h in [1,2,3,4]:
        g=A[(A["pos"]%h==0)&(A["zq"]==0)]
        out[f"h{h}"]=stat(g,f"n{h}",h)
    res["agit_downday_by_horizon"]=pd.DataFrame(out).T
    out={}
    for tr in ["rising","choppy","falling"]:
        out[tr]=stat(A[(A["zq"]==0)&(A["trend"]==tr)],"n1",1)
    res["agit_downday_by_trend"]=pd.DataFrame(out).T
    out={}
    for y,g in A[A["zq"]==0].groupby("year"):
        out[y]=stat(g,"n1",1)
    res["agit_downday_by_year"]=pd.DataFrame(out).T
    out={}
    for c,g in A[A["zq"]==0].groupby("coin"):
        out[c]=stat(g,"n1",1)
    res["agit_downday_by_coin"]=pd.DataFrame(out).T
    # graded: within agitated and z<0, deciles of z
    Aneg=A[A["z"]<0].copy()
    Aneg["zb"]=pd.qcut(Aneg["z"],5,labels=False)
    out={}
    for q,g in Aneg.groupby("zb"): out[q]=stat(g,"n1",1)
    res["agit_negz_quintiles_n1"]=pd.DataFrame(out).T
    # slope of next1 excess on -z within agitated negative z, date clustered approx via date means
    x=Aneg.dropna(subset=["n1","z"])
    sl=stats.linregress(-x["z"],x["n1"]-dr[1])
    res["agit_negz_slope"]=pd.Series({"slope_bps_per_sd":sl.slope*1e4,"t_naive":sl.slope/sl.stderr,"n":len(x)})
    # calm version for contrast
    C=D[D["agit"]=="calm"]
    Cneg=C[C["z"]<0].copy(); Cneg["zb"]=pd.qcut(Cneg["z"],5,labels=False)
    out={}
    for q,g in Cneg.groupby("zb"): out[q]=stat(g,"n1",1)
    res["calm_negz_quintiles_n1"]=pd.DataFrame(out).T
    # theme: month turn, by volume ratio tercile, 4-day horizon from last day
    M=D[D["dtm"]==0].copy()
    M["vt"]=pd.qcut(M["vr"],3,labels=False)
    out={}
    for q,g in M.groupby("vt"): out[q]=stat(g,"n4",4)
    res["monthend_n4_by_vol_tercile"]=pd.DataFrame(out).T
    out={}
    for r,g in M.groupby(M["trend"]+"_"+M["agit"]): out[r]=stat(g,"n4",4)
    res["monthend_n4_by_regime"]=pd.DataFrame(out).T
    return res

def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=[1,2,3,5,10]
    rows=[]
    for coin,ws in data["bars"].items():
        # coin drift per horizon over all windows (non-overlapping)
        drift={}
        for h in H:
            v=[]
            for w,b in ws.items():
                c=b["close"].values
                idx=np.arange(0,len(c)-h,h)
                v+=list(c[idx+h]/c[idx]-1)
            drift[h]=np.mean(v) if v else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]
            r1=c/c.shift(1)-1
            sd=r1.rolling(60,min_periods=20).std()
            r3=c/c.shift(3)-1; r5=c/c.shift(5)-1
            rng=(b["high"]-b["low"]).replace(0,np.nan)
            cl=(c-b["low"])/rng
            reg=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")
            for i in range(len(b)):
                d={"coin":coin,"win":w,"pos":i,"reg":bool(reg.iloc[i]),"r1":r1.iloc[i],"z":r1.iloc[i]/sd.iloc[i] if sd.iloc[i]>0 else np.nan,
                   "r3":r3.iloc[i],"r5":r5.iloc[i],"cl":cl.iloc[i],"year":pd.Timestamp(b["timestamp"].iloc[i]).year,
                   "day":str(b["timestamp"].iloc[i])[:10],"sd":sd.iloc[i]}
                for h in H:
                    d[f"f{h}"]=(c.iloc[i+h]/c.iloc[i]-1-drift[h]) if i+h<len(b) else np.nan
                    d[f"g{h}"]=(i%h==0)
                rows.append(d)
    df=pd.DataFrame(rows)
    R=df[df.reg&df.z.notna()]
    out={}
    out["n_reg_bars_by_coin"]=R.groupby("coin").size()
    # slope of excess fwd return (in units of coin sd) on z, all z (both signs) and down only
    res=[]
    for h in H:
        g=R[R[f"g{h}"]&R[f"f{h}"].notna()]
        for name,s in [("all",g),("down",g[g.z<0]),("up",g[g.z>0])]:
            if len(s)<30: continue
            y=s[f"f{h}"]
            sl=stats.linregress(s.z,y)
            res.append({"h":h,"set":name,"n":len(s),"slope_on_z":sl.slope,"t":sl.slope/sl.stderr,"mean_ex":y.mean(),"t_mean":y.mean()/(y.std()/np.sqrt(len(y)))})
    out["slope_by_h"]=pd.DataFrame(res)
    # buckets of z, h=1,3,5 means
    R2=R.copy(); R2["zb"]=pd.cut(R2.z,[-99,-2,-1,-0.5,0,0.5,1,2,99])
    tab={}
    for h in [1,3,5,10]:
        g=R2[R2[f"g{h}"]]
        tab[f"f{h}_mean"]=g.groupby("zb",observed=True)[f"f{h}"].mean()
        tab[f"f{h}_n"]=g.groupby("zb",observed=True)[f"f{h}"].count()
    out["by_zbucket"]=pd.DataFrame(tab)
    # down days, h=1 by coin and year
    D=R[(R.z<0)]
    out["down_h1_by_coin"]=D.groupby("coin").apply(lambda s: pd.Series({"n":len(s),"corr_z_f1":s[["z","f1"]].dropna().corr().iloc[0,1],"mean_f1":s.f1.mean()}))
    out["down_h1_by_year"]=D.groupby("year").apply(lambda s: pd.Series({"n":len(s),"corr_z_f1":s[["z","f1"]].dropna().corr().iloc[0,1],"mean_f1":s.f1.mean()}))
    # multi-day fall: r5 standardized by sd*sqrt5, forward h=1,3,5
    R3=R.copy(); R3["z5"]=R3.r5/(R3.sd*np.sqrt(5)); R3["z3"]=R3.r3/(R3.sd*np.sqrt(3))
    res=[]
    for k in ["z3","z5"]:
        for h in [1,3,5,10]:
            g=R3[R3[f"g{h}"]&R3[f"f{h}"].notna()&R3[k].notna()]
            gd=g[g[k]<0]
            for name,s in [("all",g),("down",gd)]:
                sl=stats.linregress(s[k],s[f"f{h}"])
                res.append({"past":k,"h":h,"set":name,"n":len(s),"slope":sl.slope,"t":sl.slope/sl.stderr})
    out["multiday_slopes"]=pd.DataFrame(res)
    # close location on down days
    res=[]
    for h in [1,3,5]:
        g=R[R[f"g{h}"]&(R.z<0)&R.cl.notna()&R[f"f{h}"].notna()]
        sl=stats.linregress(g.cl,g[f"f{h}"])
        res.append({"h":h,"n":len(g),"slope_on_cl":sl.slope,"t":sl.slope/sl.stderr})
    out["closeloc_down"]=pd.DataFrame(res)
    # comparison: all regimes, down days h1 slope
    A=df[df.z.notna()&df.f1.notna()&(df.z<0)]
    res=[]
    for key,s in A.groupby(A.reg):
        sl=stats.linregress(s.z,s.f1); res.append({"in_falling_agitated":key,"n":len(s),"slope":sl.slope,"t":sl.slope/sl.stderr})
    out["down_h1_reg_vs_not"]=pd.DataFrame(res)
    return out

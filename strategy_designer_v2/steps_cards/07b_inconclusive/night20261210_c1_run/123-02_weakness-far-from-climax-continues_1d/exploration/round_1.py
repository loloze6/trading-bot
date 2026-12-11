def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        # drift per horizon
        drift={}
        for h in (5,10,20):
            rr=[]
            for w,b in ws.items():
                c=b["close"].values
                for i in range(0,len(c)-h,h): rr.append(c[i+h]/c[i]-1)
            drift[h]=np.mean(rr) if rr else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; n=len(c)
            lhv=b.get("debug_info.components.fall_climax_age.last_history_value")
            for i in range(0,n,10):
                if i+10>=n: break
                tr=b.loc[i,"regime_trend"]
                if tr!="falling": continue
                f=b.loc[i,"forecast"]
                r20=c[i]/c[i-20]-1 if i>=20 else np.nan
                raw=lhv.iloc[i] if lhv is not None else np.nan
                age=raw/(-r20*100) if (i>=20 and r20<0 and pd.notna(raw)) else np.nan
                d={"coin":coin,"w":w,"i":i,"day":b.loc[i,"timestamp"],"f":f,"raw":raw,"r20":r20,"age":age,
                   "agit":b.loc[i,"regime_agitation"],"year":pd.Timestamp(b.loc[i,"timestamp"]).year}
                for h in (5,10,20):
                    d[f"x{h}"]=-(c[i+h]/c[i]-1-drift[h]) if i+h<n else np.nan
                    d[f"t{h}"]=-(c[i+h]/c[i]-1) if i+h<n else np.nan
                rows.append(d)
    df=pd.DataFrame(rows)
    def tday(s,sub):
        g=sub.groupby("day")[s].sum()
        m=sub[s].mean(); se=sub[s].std()/np.sqrt(len(sub))
        gt=g.mean()/(g.std()/np.sqrt(len(g))) if len(g)>2 else np.nan
        return pd.Series({"n":len(sub),"days":len(g),"mean":m,"t_day":gt})
    out={}
    act=df[df.f<0]
    out["active_vs_all_falling"]=pd.DataFrame({"active":tday("x10",act),"inactive":tday("x10",df[df.f>=0]),"all":tday("x10",df)}).T
    out["age_check"]=act["age"].describe()
    a=act.dropna(subset=["age"]).copy()
    a["ageq"]=pd.qcut(a.age.rank(method="first"),4,labels=["a1","a2","a3","a4"])
    a["fallq"]=pd.qcut(a.r20.rank(method="first"),4,labels=["deep","f2","f3","shallow"])
    out["by_age_q"]=a.groupby("ageq").apply(lambda s:pd.concat([tday("x10",s),pd.Series({"age_mean":s.age.mean()})]))
    out["by_fall_q"]=a.groupby("fallq").apply(lambda s:tday("x10",s))
    out["age_x_fall_mean"]=a.pivot_table(index="ageq",columns="fallq",values="x10",aggfunc="mean")
    out["by_agit"]=act.groupby("agit").apply(lambda s:tday("x10",s))
    out["by_year"]=act.groupby("year").apply(lambda s:tday("x10",s))
    out["by_coin"]=act.groupby("coin").apply(lambda s:tday("x10",s))
    out["horizons"]=pd.DataFrame({h:tday(f"x{h}",act.dropna(subset=[f"x{h}"])) for h in (5,10,20)}).T
    out["total_move10"]=tday("t10",act)
    out["corr_age_x10"]=a[["age","x10"]].corr(method="spearman").iloc[0,1]
    out["corr_r20_x10"]=a[["r20","x10"]].corr(method="spearman").iloc[0,1]
    return out

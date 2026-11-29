def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].astype(float).reset_index(drop=True)
            allr.append(c.pct_change())
        mu=pd.concat(allr).mean()
        for w,b in ws.items():
            c=b["close"].astype(float).reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"]).reset_index(drop=True)
            r=c.pct_change(); v=r.rolling(20).std(); z=r/v
            tr=(c/c.shift(60)-1)*100
            d=pd.DataFrame({"coin":coin,"w":w,"year":ts.dt.year,"day":ts.dt.floor("D"),"z":z,"tr":tr,"vol":v})
            d["d1"]=c.shift(-1)/c-1-mu
            for h in [1,2,3,5]:
                d[f"d2_{h}"]=c.shift(-1-h)/c.shift(-1)-1-h*mu
            d["d1to3"]=c.shift(-3)/c-1-3*mu
            rows.append(d)
    D=pd.concat(rows).dropna(subset=["z","tr"])
    D["prof"]=np.where(D.tr< -10,"falling",np.where(D.tr>10,"rising","choppy"))
    D["zb"]=pd.cut(D.z,[-99,-3,-2,-1,0,1,2,3,99])
    def agg(g,col):
        g=g.dropna(subset=[col])
        s=g.groupby("day")[col].sum(); n=len(g)
        m=g[col].mean()
        dd=g[col]-m; sd=dd.groupby(g["day"]).sum()
        se=np.sqrt((sd**2).sum())/n if n>0 else np.nan
        return pd.Series({"n":n,"mean%":100*m,"t":m/se if se>0 else np.nan})
    out={}
    cols=["d1","d2_1","d2_2","d2_3","d2_5","d1to3"]
    F=D[D.prof=="falling"]
    tab=[]
    for zb,g in F.groupby("zb",observed=True):
        for col in cols:
            a=agg(g,col); tab.append([str(zb),col,a.n,round(a["mean%"],3),round(a.t,2)])
    out["falling_by_z"]=pd.DataFrame(tab,columns=["zb","measure","n","mean%","t"]).pivot(index="zb",columns="measure",values="t")
    out["falling_by_z_mean"]=pd.DataFrame(tab,columns=["zb","measure","n","mean%","t"]).pivot(index="zb",columns="measure",values="mean%")
    out["falling_by_z_n"]=F.groupby("zb",observed=True).size()
    tab=[]
    for p,g in D[D.z>=2].groupby("prof"):
        for col in cols:
            a=agg(g,col); tab.append([p,col,a.n,round(a["mean%"],3),round(a.t,2)])
    out["bigrise_by_prof"]=pd.DataFrame(tab,columns=["prof","measure","n","mean%","t"])
    B=F[F.z>=2]
    tab=[]
    for k in ["coin","year"]:
        for key,g in B.groupby(k):
            a1=agg(g,"d1");a2=agg(g,"d2_1");a3=agg(g,"d2_3")
            tab.append([k,key,a1.n,round(a1["mean%"],2),round(a1.t,2),round(a2["mean%"],2),round(a2.t,2),round(a3["mean%"],2),round(a3.t,2)])
    out["big_falling_by_coin_year"]=pd.DataFrame(tab,columns=["by","key","n","d1%","t1","d2%","t2","d2_3%","t3"])
    # day-1 conditioned
    B=B.dropna(subset=["d1","d2_1"])
    B["d1pos"]=B.d1>0
    tab=[]
    for k,g in B.groupby("d1pos"):
        a=agg(g,"d2_1");b=agg(g,"d2_3");tab.append([k,a.n,round(a["mean%"],2),round(a.t,2),round(b["mean%"],2),round(b.t,2)])
    out["by_day1_sign"]=pd.DataFrame(tab,columns=["d1pos","n","d2%","t","d2_3%","t3"])
    out["corr_z_d1_falling_zge2"]=float(F[F.z>=2][["z","d1"]].dropna().corr().iloc[0,1])
    out["corr_z_d2_falling_zge2"]=float(F[F.z>=2][["z","d2_1"]].dropna().corr().iloc[0,1])
    return out

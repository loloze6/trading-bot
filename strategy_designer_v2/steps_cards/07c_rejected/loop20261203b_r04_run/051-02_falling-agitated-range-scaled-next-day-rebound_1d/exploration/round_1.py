import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H=[1,2,3,5,10]
    rows=[]
    allret={h:{} for h in H}
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); hi=b["high"].astype(float); lo=b["low"].astype(float)
            rng=(hi-lo).rolling(30,min_periods=20).mean()
            d=c.diff()
            sf=(-d).clip(lower=0)/rng
            su=d.clip(lower=0)/rng
            clv=(c-lo)/(hi-lo).replace(0,np.nan)
            r5=c/c.shift(5)-1
            prevdown=(d.shift(1)<0).astype(float)
            dayrng=(hi-lo)/rng
            fa=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")
            n=len(b)
            for h in H:
                fr=c.shift(-h)/c-1
                grid=(np.arange(n)%h==0)
                allret[h].setdefault(coin,[]).extend(fr[grid].dropna().tolist())
                df=pd.DataFrame({"coin":coin,"win":w,"year":pd.to_datetime(b["timestamp"]).dt.year,
                    "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),"h":h,"fr":fr,"sf":sf,"su":su,
                    "clv":clv,"r5":r5,"pd":prevdown,"dr":dayrng,"fa":fa,"grid":grid,"down":d<0})
                rows.append(df[grid])
    D=pd.concat(rows).dropna(subset=["fr","sf"])
    drift={h:{c:np.mean(v) for c,v in allret[h].items()} for h in H}
    sd={h:{c:np.std(v,ddof=1) for c,v in allret[h].items()} for h in H}
    D["ex"]=D.apply(lambda r:r.fr-drift[r.h][r.coin],axis=1)
    def summ(g):
        dd=g.groupby("day")["ex"].sum(); n=len(g)
        m=g["ex"].mean(); se=np.sqrt((dd**2).sum())/n if n>1 else np.nan
        return pd.Series({"n":n,"days":len(dd),"mean%":100*m,"t":m/se if se>0 else np.nan,"meanraw%":100*g["fr"].mean()})
    out={}
    F=D[D.fa]
    out["fa_down_vs_up_byh"]=F.groupby(["h","down"]).apply(summ)
    Fd=F[F.down].copy()
    Fd["q"]=Fd.groupby("h")["sf"].transform(lambda x:pd.qcut(x,4,labels=False,duplicates="drop"))
    out["fa_down_by_sf_quartile"]=Fd.groupby(["h","q"]).apply(summ)
    Fu=F[~F.down].copy()
    Fu["q"]=Fu.groupby("h")["su"].transform(lambda x:pd.qcut(x,3,labels=False,duplicates="drop"))
    out["fa_up_by_su_tercile"]=Fu.groupby(["h","q"]).apply(summ)
    out["fa_down_h1_by_coin"]=Fd[Fd.h==1].groupby("coin").apply(summ)
    out["fa_down_h3_by_year"]=Fd[Fd.h==3].groupby("year").apply(summ)
    Fd["clvq"]=pd.cut(Fd["clv"],[-0.01,0.33,0.67,1.01],labels=["low","mid","high"])
    out["fa_down_by_closeloc"]=Fd[Fd.h.isin([1,3,5])].groupby(["h","clvq"]).apply(summ)
    out["fa_down_by_prevdown"]=Fd[Fd.h.isin([1,3])].groupby(["h","pd"]).apply(summ)
    F2=F.copy(); F2["r5q"]=F2.groupby("h")["r5"].transform(lambda x:pd.qcut(x,4,labels=False,duplicates="drop"))
    out["fa_all_by_r5_quartile"]=F2[F2.h.isin([1,3,5])].groupby(["h","r5q"]).apply(summ)
    F2["drq"]=F2.groupby("h")["dr"].transform(lambda x:pd.qcut(x,3,labels=False,duplicates="drop"))
    out["fa_down_by_dayrange"]=F2[F2.down&F2.h.isin([1,3])].groupby(["h","drq"]).apply(summ)
    Nd=D[(~D.fa)&D.down&D.h.isin([1,3])].copy()
    Nd["q"]=Nd.groupby("h")["sf"].transform(lambda x:pd.qcut(x,4,labels=False,duplicates="drop"))
    out["notfa_down_by_sf"]=Nd.groupby(["h","q"]).apply(summ)
    out["usual_move_sd%"]=pd.DataFrame({h:{c:100*v for c,v in sd[h].items()} for h in H})
    out["corr_sf_ex_fa_down"]=Fd.groupby("h").apply(lambda g:stats.spearmanr(g.sf,g.ex)[0])
    return out

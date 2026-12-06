import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows=[]
    allret={}
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].astype(float); hi=b["high"].astype(float); lo=b["low"].astype(float)
            rng=(hi-lo).rolling(30,min_periods=20).mean()
            d=c.diff()
            sf=(-d).clip(lower=0)/rng
            dr=(hi-lo)/rng
            clv=(c-lo)/(hi-lo).replace(0,np.nan)
            fa=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")
            n=len(b)
            for h in [1,2]:
                fr=c.shift(-h)/c-1
                grid=(np.arange(n)%h==0)
                allret.setdefault((h,coin),[]).extend(fr[grid].dropna().tolist())
                df=pd.DataFrame({"coin":coin,"win":w,"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                    "h":h,"fr":fr,"sf":sf,"dr":dr,"clv":clv,"fa":fa,"down":d<0,
                    "fc":b["forecast"].astype(float),
                    "alloc":b["postRebalance_current_allocation"].astype(float),
                    "lowpart":(c-lo)/rng})
                rows.append(df[grid])
    D=pd.concat(rows).dropna(subset=["fr","sf"])
    drift={k:np.mean(v) for k,v in allret.items()}
    D["ex"]=[r-drift[(h,c)] for r,h,c in zip(D.fr,D.h,D.coin)]
    def summ(g):
        dd=g.groupby("day")["ex"].sum(); n=len(g)
        m=g["ex"].mean(); se=np.sqrt((dd**2).sum())/n if n>1 else np.nan
        return pd.Series({"n":n,"days":len(dd),"mean%":100*m,"t":m/se if se>0 else np.nan})
    out={}
    F=D[D.fa&D.down].copy()
    F["sfh"]=F.groupby("h")["sf"].transform(lambda x:(x>x.median()).astype(int))
    F["drh"]=F.groupby("h")["dr"].transform(lambda x:(x>x.median()).astype(int))
    out["sf_half_x_dr_half"]=F.groupby(["h","sfh","drh"]).apply(summ)
    out["sf_tophalf_by_window_h1"]=F[(F.h==1)&(F.sfh==1)].groupby("win").apply(summ)
    out["sf_tophalf_by_coin_h2"]=F[(F.h==2)&(F.sfh==1)].groupby("coin").apply(summ)
    F["fcq"]=F.groupby("h")["fc"].transform(lambda x:pd.qcut(x.rank(method="first"),4,labels=False))
    out["by_recorded_forecast_q"]=F.groupby(["h","fcq"]).apply(summ)
    out["fc_vs_sf_spearman"]=F[F.h==1].pipe(lambda g:stats.spearmanr(g.fc,g.sf)[0])
    out["fc_zero_share_downdays"]=float((F[F.h==1].fc<=0).mean())
    # strength-weighted by sf raw, h1
    g=F[F.h==1]
    w=g.sf; m=(w*g.ex).sum()/w.sum()
    dd=(w*(g.ex-m)).groupby(g.day).sum(); se=np.sqrt((dd**2).sum())/w.sum()
    out["sf_weighted_h1_mean%_t"]=f"{100*m:.3f} t {m/se:.2f}"
    w=g.sf*g.dr; m=(w*g.ex).sum()/w.sum()
    dd=(w*(g.ex-m)).groupby(g.day).sum(); se=np.sqrt((dd**2).sum())/w.sum()
    out["sf_x_dr_weighted_h1_mean%_t"]=f"{100*m:.3f} t {m/se:.2f}"
    # book: alloc on FA down days vs next return
    out["alloc_mean_by_sfq_h1"]=g.assign(q=pd.qcut(g.sf,4,labels=False)).groupby("q")[["alloc","fc"]].mean()
    out["spearman_dr_ex_h1"]=stats.spearmanr(g.dr,g.ex)[0]
    out["spearman_sf_ex_h1"]=stats.spearmanr(g.sf,g.ex)[0]
    return out

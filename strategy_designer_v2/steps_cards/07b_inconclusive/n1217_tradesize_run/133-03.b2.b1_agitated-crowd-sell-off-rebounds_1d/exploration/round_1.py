import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    allret={h:[] for h in (1,2,3,5)}
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            for h in (1,2,3,5):
                idx=np.arange(0,len(b)-h,h)
                allret[h]+=list(c[idx+h]/c[idx]-1)
    mu={h:np.mean(allret[h]) for h in allret}
    sd={h:np.std(allret[h]) for h in allret}
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; f=b["forecast"].fillna(0).values
            df=np.diff(np.r_[0,f])
            raw=b.get("debug_info.components.crowd_burst_fall.last_history_value")
            r1=np.r_[np.nan,c[1:]/c[:-1]-1]
            for i in range(len(b)):
                if df[i]>=2 and f[i]>0:
                    d={"coin":coin,"w":w,"pos":i,"year":pd.Timestamp(b["timestamp"].iloc[i]).year,
                       "trend":b["regime_trend"].iloc[i],"agit":b["regime_agitation"].iloc[i],
                       "fc":f[i],"r1":r1[i],"wd":pd.Timestamp(b["timestamp"].iloc[i]).weekday(),
                       "day":pd.Timestamp(b["timestamp"].iloc[i]).floor("D")}
                    for h in (1,2,3,5):
                        d[f"u{h}"]=(c[i+h]/c[i]-1-mu[h]) if i+h<len(b) else np.nan
                    rows.append(d)
    s=pd.DataFrame(rows)
    def summ(g,col="u2"):
        x=g[col].dropna()
        dd=g.dropna(subset=[col]).groupby("day")[col].sum()
        t=dd.mean()/(dd.std()/np.sqrt(len(dd))) if len(dd)>2 else np.nan
        return pd.Series({"n":len(x),"mean":x.mean(),"t_day":t,"hit":(x>0).mean()})
    out={}
    out["usual_sd"]=pd.Series(sd)
    out["by_h_allsignals"]=pd.DataFrame({h:summ(s,f"u{h}") for h in (1,2,3,5)}).T
    out["grid2"]=summ(s[s.pos%2==0])
    out["by_coin"]=s.groupby("coin").apply(summ)
    out["by_year"]=s.groupby("year").apply(summ)
    out["by_trend"]=s.groupby("trend").apply(summ)
    s["fq"]=pd.qcut(s.fc.rank(method="first"),3,labels=["lo","mid","hi"])
    out["by_fc_tercile"]=s.groupby("fq").apply(summ)
    s["fallq"]=pd.qcut(s.r1.rank(method="first"),3,labels=["deep","mid","small"])
    out["by_fall_tercile"]=s.groupby("fallq").apply(summ)
    out["by_fc_tercile_u5"]=s.groupby("fq").apply(lambda g:summ(g,"u5"))
    out["by_fall_u5"]=s.groupby("fallq").apply(lambda g:summ(g,"u5"))
    out["by_trend_u5"]=s.groupby("trend").apply(lambda g:summ(g,"u5"))
    return out

import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    usual={}
    for coin,ws in data["bars"].items():
        allret={h:[] for h in (5,10,20,40)}
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            n=len(b)
            for h in allret:
                for i in range(0,n-h,h):
                    allret[h].append(c[i+h]/c[i]-1)
            rc=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
            age=np.zeros(n,int); run=0
            for i in range(n):
                run=run+1 if rc[i] else 0
                age[i]=run
            col="debug_info.components.calm_uptrend_age.last_history_value"
            comp=b[col].values if col in b.columns else np.full(n,np.nan)
            # also 20d past return, 90d vol
            lr=np.log(b["close"]).diff()
            vol20=lr.rolling(20).std().values
            past20=(b["close"]/b["close"].shift(20)-1).values
            for h in (5,10,20,40):
                for i in range(0,n-h,h):
                    if rc[i]:
                        rows.append(dict(coin=coin,w=w,h=h,i=i,age=age[i],comp=comp[i],
                            ret=c[i+h]/c[i]-1,past20=past20[i],vol20=vol20[i],
                            ts=b["timestamp"].iloc[i],fc=b["forecast"].iloc[i]))
        usual[coin]={h:(np.mean(v),np.std(v),len(v)) for h,v in allret.items()}
    d=pd.DataFrame(rows)
    d["drift"]=[usual[c][h][0] for c,h in zip(d.coin,d.h)]
    d["ex"]=d.ret-d.drift
    out={}
    out["usual"]=pd.DataFrame({(c,h):dict(mean=v[0],sd=v[1],n=v[2]) for c,u in usual.items() for h,v in u.items()}).T
    def summ(g):
        return pd.Series(dict(n=len(g),ret=g.ret.mean(),ex=g.ex.mean(),
            t_ex=stats.ttest_1samp(g.ex,0).statistic if len(g)>2 else np.nan,
            up=(g.ret>0).mean()))
    out["by_h"]=d.groupby("h").apply(summ)
    d["ageq"]=d.groupby("h")["comp"].transform(lambda s: pd.qcut(s.rank(method="first"),3,labels=False) if s.notna().sum()>5 else np.nan)
    out["by_h_compage_tercile"]=d.groupby(["h","ageq"]).apply(summ)
    d["ageb"]=pd.cut(d.age,[0,20,40,80,160,1000])
    out["by_h_runage"]=d.groupby(["h","ageb"]).apply(summ)
    d20=d[d.h==20]
    out["h20_coin"]=d20.groupby("coin").apply(summ)
    out["h20_window"]=d20.groupby("w").apply(summ)
    out["h20_year"]=d20.groupby(d20.ts.dt.year).apply(summ)
    d20=d20.copy()
    d20["p20q"]=pd.qcut(d20.past20.rank(method="first"),3,labels=False)
    d20["v20q"]=pd.qcut(d20.vol20.rank(method="first"),3,labels=False)
    out["h20_past20_tercile"]=d20.groupby("p20q").apply(summ)
    out["h20_vol20_tercile"]=d20.groupby("v20q").apply(summ)
    for h in (5,10,20,40):
        g=d[(d.h==h)&d.comp.notna()]
        if len(g)>5:
            out[f"corr_comp_ex_h{h}"]=f"r={np.corrcoef(g.comp,g.ex)[0,1]:.3f} n={len(g)}"
        g=d[d.h==h]
        out[f"corr_runage_ex_h{h}"]=f"r={np.corrcoef(g.age,g.ex)[0,1]:.3f} n={len(g)}"
        out[f"corr_past20_ex_h{h}"]=f"r={g[['past20','ex']].dropna().corr().iloc[0,1]:.3f}"
    out["comp_desc"]=d.comp.describe()
    return out

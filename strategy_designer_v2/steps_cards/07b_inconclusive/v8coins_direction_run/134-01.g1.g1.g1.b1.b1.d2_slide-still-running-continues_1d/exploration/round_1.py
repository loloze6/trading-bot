def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    drift={}
    for coin,ws in data["bars"].items():
        g=[]
        for w,b in ws.items():
            c=b["close"].values
            for i in range(0,len(c)-10,10):
                g.append(c[i+10]/c[i]-1)
        drift[coin]=np.mean(g) if g else np.nan
        sd10=np.std(g,ddof=1) if len(g)>1 else np.nan
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"]
            r=c.pct_change()
            sd=r.rolling(20).std()
            fall=r.shift(2)/sd.shift(2)
            slide=(c/c.shift(2)-1)/sd
            last=r/sd
            fwd=c.shift(-10)/c-1
            day=pd.to_datetime(b["timestamp"]).dt.floor("D")
            fc=pd.to_numeric(b["forecast"],errors="coerce")
            reg=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")
            sit=reg&(fall<=-2)
            for i in np.where(sit.values)[0]:
                if np.isnan(fwd.iloc[i]): continue
                rows.append(dict(coin=coin,w=w,day=day.iloc[i],fc=fc.iloc[i],fall=fall.iloc[i],
                    slide=slide.iloc[i],last=last.iloc[i],fwd=fwd.iloc[i],
                    un=-(fwd.iloc[i]-drift[coin]),sd10=sd10,year=day.iloc[i].year))
    d=pd.DataFrame(rows)
    d["case"]=d.fc<=-2
    d["active"]=d.fc<0
    def tday(x):
        s=x.groupby("day")["un"].sum()-x.groupby("day")["un"].count()*x["un"].mean()
        n=x["day"].nunique()
        se=np.sqrt((s**2).sum()*n/(n-1))/len(x) if n>1 else np.nan
        return pd.Series(dict(n=len(x),days=n,mean=x.un.mean(),t=x.un.mean()/se if se else np.nan))
    out={}
    out["groups"]=pd.DataFrame({"all_sit":tday(d),"case":tday(d[d.case]),"active_not_case":tday(d[d.active&~d.case]),"flat_fc0":tday(d[~d.active])})
    c=d[d.case].copy()
    sp={}
    for k in ["fc","fall","slide","last"]:
        sp[k]=stats.spearmanr(c[k],c["un"])[0]
        sp[k+"_allsit"]=stats.spearmanr(d[k],d["un"])[0]
    out["spearman_un"]=pd.Series(sp)
    c["fq"]=pd.qcut(c.fc.rank(method="first"),3,labels=["strongest","mid","weakest"])
    out["case_by_fc_tercile"]=c.groupby("fq").apply(tday)
    c["sq"]=pd.qcut(c.slide.rank(method="first"),3,labels=["deep","mid","shallow"])
    out["case_by_slide"]=c.groupby("sq").apply(tday)
    c["lq"]=pd.qcut(c["last"].rank(method="first"),3,labels=["lowlast","mid","highlast"])
    out["case_by_last"]=c.groupby("lq").apply(tday)
    d["sq"]=pd.qcut(d.slide.rank(method="first"),4,labels=["q1deep","q2","q3","q4up"])
    out["allsit_by_slide"]=d.groupby("sq").apply(tday)
    out["case_by_coin"]=c.groupby("coin").apply(tday)
    out["case_by_year"]=c.groupby("year").apply(tday)
    return out

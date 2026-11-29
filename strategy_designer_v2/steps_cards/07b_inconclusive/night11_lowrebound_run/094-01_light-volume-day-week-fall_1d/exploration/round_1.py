def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].values; v=b["volume"].astype(float)
            prior=v.shift(1).rolling(30,min_periods=30).mean()
            lr=np.log(v/prior)
            fc=b["forecast"].values
            r1=b["close"].pct_change().values
            r60=b["close"]/b["close"].shift(60)-1
            n=len(b)
            for i in range(0,n-7,7):
                rows.append(dict(coin=coin,w=w,year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                    day=pd.Timestamp(b["timestamp"].iloc[i]).normalize(),
                    lr=lr.iloc[i],fc=fc[i],r1=r1[i],r60=r60.iloc[i],
                    f7=c[i+7]/c[i]-1))
    d=pd.DataFrame(rows)
    d["ex"]=d["f7"]-d.groupby("coin")["f7"].transform("mean")
    def tday(s,days):
        g=s.groupby(days).sum(); n=len(g)
        # mean per case, se from day sums
        m=s.mean(); se=np.sqrt(((g - s.groupby(days).count()*m)**2).sum())/len(s)
        return m, m/se if se>0 else np.nan, n
    def summ(df):
        m,t,n=tday(df["ex"],df["day"]); return pd.Series(dict(n=len(df),days=n,mean_ex=m,t=t,mean_raw=df["f7"].mean()))
    out={}
    dd=d.dropna(subset=["lr"]).copy()
    dd["q"]=pd.qcut(dd["lr"],5,labels=["q1light","q2","q3","q4","q5heavy"])
    out["by_lr_quintile"]=dd.groupby("q").apply(summ)
    light=dd[dd["fc"]<0]
    out["light_by_coin"]=light.groupby("coin").apply(summ)
    out["light_by_year"]=light.groupby("year").apply(summ)
    light=light.copy()
    light["dir"]=np.where(light["r1"]>0,"up","down")
    out["light_by_daydir"]=light.groupby("dir").apply(summ)
    light["trend"]=pd.cut(light["r60"],[-9,-0.1,0.1,99],labels=["falling","choppy","rising"])
    out["light_by_trend"]=light.groupby("trend").apply(summ)
    light["fq"]=pd.qcut(light["fc"],3,labels=["strongest","mid","weakest"])
    out["light_by_fc_tercile"]=light.groupby("fq").apply(summ)
    out["all_cases"]=summ(dd).to_frame().T
    return out

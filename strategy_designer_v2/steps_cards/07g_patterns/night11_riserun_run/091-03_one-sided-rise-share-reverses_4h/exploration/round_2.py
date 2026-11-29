def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float).values; o=b["open"].astype(float).values
            h=b["high"].astype(float).values; l=b["low"].astype(float).values
            n=len(c); s=pd.Series(c)
            r1=s.pct_change().values
            r6=(s/s.shift(6)-1).values
            r360=(s/s.shift(360)-1).values
            vol30=pd.Series(r1).rolling(180).std().values
            rng=(h-l)/c
            rng6=(s.rolling(6).max()-s.rolling(6).min()).values/c
            ts=pd.to_datetime(b["timestamp"])
            for t in range(0,n-18,18):
                rows.append(dict(coin=coin,w=w,fwd=c[t+18]/c[t]-1,r1=r1[t],r6=r6[t],r360=r360[t],
                    vol=vol30[t],rng=rng[t],rngz=rng[t]/vol30[t] if vol30[t]>0 else np.nan,
                    r6z=r6[t]/(vol30[t]*np.sqrt(6)) if vol30[t]>0 else np.nan,
                    up=c[t]>o[t],yr=ts.iloc[t].year,day=ts.iloc[t].normalize(),wn=int(w[1:])))
    d=pd.DataFrame(rows)
    d["ex"]=d["fwd"]-d.groupby("coin")["fwd"].transform("mean")
    d["half"]=np.where(d["wn"]<=9,"w1-9","w10-18")
    def tab(g):
        x=g.dropna(subset=["ex"])
        dd=x.groupby("day")["ex"].sum(); G=len(dd)
        m=x["ex"].mean(); n=len(x)
        se=np.sqrt((dd-dd.mean()*0).pow(2).sum()*0+((x.groupby("day")["ex"].apply(lambda v:(v-m).sum()))**2).sum()*G/(G-1))/n if G>1 else np.nan
        return pd.Series(dict(n=n,days=G,mean_pct=100*m,t_cl=m/se if se>0 else np.nan))
    out={}
    d["trend"]=pd.cut(d["r360"],[-9,-0.1,0.1,99],labels=["fall","chop","rise"])
    rs=d[(d.trend=="rise")&d.r6z.notna()].copy()
    rs["q"]=pd.qcut(rs["r6z"].rank(method="first"),5,labels=False)
    out["rise_by_r6z_quint"]=rs.groupby("q").apply(tab).round(3)
    out["rise_r6neg_by_half"]=rs[rs.r6<0].groupby("half").apply(tab).round(3)
    out["rise_r6neg_by_year"]=rs[rs.r6<0].groupby("yr").apply(tab).round(3)
    out["rise_r6neg_by_coin"]=rs[rs.r6<0].groupby("coin").apply(tab).round(3)
    out["rise_corr_r6z_ex"]=float(rs[["r6z","ex"]].corr().iloc[0,1])
    nf=d[(d.trend!="fall")&d.rngz.notna()].copy()
    nf["q"]=pd.qcut(nf["rngz"].rank(method="first"),5,labels=False)
    out["nonfall_rngz_quint_x_up"]=nf.groupby(["q","up"]).apply(tab).round(3)
    out["nonfall_top_rngz_by_half"]=nf[nf.q==4].groupby("half").apply(tab).round(3)
    out["nonfall_top_rngz_by_year"]=nf[nf.q==4].groupby("yr").apply(tab).round(3)
    out["by_trend"]=d.groupby("trend").apply(tab).round(3)
    return out

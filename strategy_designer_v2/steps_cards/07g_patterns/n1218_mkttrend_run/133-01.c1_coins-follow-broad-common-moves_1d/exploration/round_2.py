def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            oc=[k for k in b.columns if k.startswith("other_close_")]
            O=b[oc].astype(float)
            olr=np.log(O).diff()
            clr=np.log(c).diff()
            allr=pd.concat([olr,clr.rename("self")],axis=1)
            mkt=allr.mean(axis=1,skipna=True)
            m3=mkt.rolling(3).sum(); c3=clr.rolling(3).sum()
            sd3=m3.abs().rolling(60,min_periods=20).mean().shift(1)
            br=np.sign(allr).mean(axis=1).rolling(3).mean()
            br3=np.sign(allr.rolling(3).sum()).mean(axis=1)
            nco=allr.notna().sum(axis=1)
            fwd=c.shift(-H)/c-1
            for i in range(0,len(b),H):
                if pd.isna(fwd.iloc[i]): continue
                rows.append(dict(coin=coin,w=w,ts=b["timestamp"].iloc[i],fwd=fwd.iloc[i],
                    mz=m3.iloc[i]/sd3.iloc[i] if sd3.iloc[i]>0 else np.nan,m3=m3.iloc[i],
                    c3=c3.iloc[i],br=br.iloc[i],br3=br3.iloc[i],nco=nco.iloc[i],
                    tr=b["regime_trend"].iloc[i],ag=b["regime_agitation"].iloc[i]))
    df=pd.DataFrame(rows)
    df["ex"]=df["fwd"]-df.groupby("coin")["fwd"].transform("mean")
    df["day"]=pd.to_datetime(df["ts"]).dt.floor("D")
    df["wn"]=df.w.str[1:].astype(int)
    df["half"]=np.where(df.wn<=9,"w1-9","w10-18")
    out={}
    def clt(g,x,y="ex"):
        g=g.dropna(subset=[x,y])
        if len(g)<30: return pd.Series({"n":len(g),"days":0,"slope_t":np.nan,"mean_signed":np.nan,"t_signed":np.nan})
        X=g[x]-g[x].mean(); Y=g[y]-g[y].mean()
        b=(X*Y).sum()/(X*X).sum(); e=Y-b*X
        s=(X*e).groupby(g.day).sum(); se=np.sqrt((s**2).sum()*len(s)/(len(s)-1))/(X*X).sum()
        sg=np.sign(g[x])*g[y]; d=sg.groupby(g.day).sum()
        return pd.Series({"n":len(g),"days":g.day.nunique(),"slope_t":b/se,"mean_signed":sg.mean(),"t_signed":d.mean()/d.std()*np.sqrt(len(d))})
    df["reg"]=df.tr+" "+df.ag
    out["by regime: coin c3 continuation"]=df.groupby("reg").apply(lambda g: clt(g,"c3")).round(4)
    out["by regime: market mz continuation"]=df.groupby("reg").apply(lambda g: clt(g,"mz")).round(4)
    out["by trend: c3"]=df.groupby("tr").apply(lambda g: clt(g,"c3")).round(4)
    out["falling calm c3 by half"]=df[df.reg=="falling calm"].groupby("half").apply(lambda g: clt(g,"c3")).round(4)
    out["choppy c3 by half"]=df[df.tr=="choppy"].groupby("half").apply(lambda g: clt(g,"c3")).round(4)
    out["falling calm c3 by coin"]=df[df.reg=="falling calm"].groupby("coin").apply(lambda g: clt(g,"c3")).round(4)
    # breadth gradient (>=6 coins)
    g=df[(df.nco>=6)].dropna(subset=["br3","m3"]).copy()
    g["absb"]=g.br3.abs(); g["s"]=np.sign(g.m3)
    g["sex"]=g.ex*g.s
    g["bq"]=pd.cut(g.absb,[-0.01,0.34,0.5,0.67,0.84,1.01])
    out["breadth of 3d moves -> signed coin ex"]=g.groupby("bq").agg(n=("sex","size"),sex=("sex","mean"),days=("day","nunique")).round(4)
    out["breadth slope (sign*absb)"]=clt(g.assign(x=g.s*g.absb),"x").round(4)
    out["breadth by half"]=g.assign(x=g.s*g.absb).groupby("half").apply(lambda h: clt(h,"x")).round(4)
    out["broad up vs down (absb>=.67)"]=g[g.absb>=0.67].groupby("s").agg(n=("ex","size"),ex=("ex","mean"),days=("day","nunique")).round(4)
    return out

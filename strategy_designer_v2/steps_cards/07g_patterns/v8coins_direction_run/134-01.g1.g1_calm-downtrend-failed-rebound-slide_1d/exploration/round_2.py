def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=10
    rows=[]; grid=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r=c.pct_change()
            sd=r.rolling(20,min_periods=15).std()
            z1=r/sd
            slide=(c/c.shift(2)-1)/(sd*np.sqrt(2))
            ret5=(c/c.shift(5)-1)/(sd*np.sqrt(5))
            fwd=c.shift(-H)/c-1
            reg=b["regime_trend"].astype(str)+" "+b["regime_agitation"].astype(str)
            for i in range(0,len(b)-H,H):
                grid.append((coin,fwd[i]))
            ts=pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin":coin,"w":w,"day":ts.dt.floor("D"),"yr":ts.dt.year,
                "reg":reg,"ag":b["regime_agitation"].astype(str),"tr":b["regime_trend"].astype(str),
                "z1":z1,"fall2":z1.shift(2),"slide":slide,"ret5":ret5,"fwd":fwd}))
    df=pd.concat(rows,ignore_index=True)
    g=pd.DataFrame(grid,columns=["coin","fwd"]).dropna()
    drift=g.groupby("coin")["fwd"].mean()
    df["ex"]=df["fwd"]-df["coin"].map(drift)
    def space(d):
        keep=[];last={}
        for idx,row in d.sort_values(["coin","day"]).iterrows():
            k=(row["coin"],row["w"])
            if k in last and (row["day"]-last[k]).days<H: continue
            last[k]=row["day"]; keep.append(idx)
        return d.loc[keep]
    def reg_t(d,x):
        d=d.dropna(subset=[x,"ex"])
        if len(d)<5: return pd.Series({"n":len(d)})
        s=stats.linregress(d[x],d["ex"])
        return pd.Series({"n":len(d),"days":d["day"].nunique(),"slope":s.slope,"t":s.slope/s.stderr,"mean_ex":d["ex"].mean(),
                          "t_mean":d["ex"].mean()/(d["ex"].std()/np.sqrt(len(d)))})
    out={}
    # A: calm market, up day graded (z1>=1), all trends
    up=space(df[(df["ag"]=="calm")&(df["z1"]>=1)].dropna(subset=["ex"]))
    out["calm up day z>=1 reg on z1"]=reg_t(up,"z1")
    out["calm up day by trend"]=up.groupby("tr")["ex"].agg(["count","mean"])
    up["zb"]=pd.cut(up["z1"],[1,1.5,2,3,99])
    out["calm up day z bins"]=up.groupby("zb")["ex"].agg(["count","mean"])
    out["calm up day z>=2 by coin"]=up[up["z1"]>=2].groupby("coin")["ex"].agg(["count","mean"])
    out["calm up day z>=2 by year"]=up[up["z1"]>=2].groupby("yr")["ex"].agg(["count","mean"])
    # agitated contrast
    upa=space(df[(df["ag"]=="agitated")&(df["z1"]>=1)].dropna(subset=["ex"]))
    out["agitated up day reg on z1"]=reg_t(upa,"z1")
    # B: falling calm sharp fall: slide regression, and by coin
    fc=space(df[(df["reg"]=="falling calm")&(df["fall2"]<=-2)].dropna(subset=["ex","slide"]))
    out["fc sharpfall reg on slide"]=reg_t(fc,"slide")
    out["fc sharpfall slide<=0 by coin"]=fc[fc["slide"]<=0].groupby("coin")["ex"].agg(["count","mean"])
    # calm (any trend) sharp fall slide
    ca=space(df[(df["ag"]=="calm")&(df["fall2"]<=-2)].dropna(subset=["ex","slide"]))
    out["calm sharpfall reg on slide"]=reg_t(ca,"slide")
    # C: falling calm 5d scaled return: U-shape; regress on |ret5| and on ret5>0 part
    f=space(df[df["reg"]=="falling calm"].dropna(subset=["ret5","ex"]))
    f["pos5"]=f["ret5"].clip(lower=0); f["neg5"]=f["ret5"].clip(upper=0)
    out["fc ret5 positive part"]=reg_t(f[f["ret5"]>0],"ret5")
    out["fc ret5 negative part"]=reg_t(f[f["ret5"]<0],"ret5")
    # D: book by coin and year
    dd=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            dd.append(d.assign(coin=coin,w=w))
    dd=pd.concat(dd,ignore_index=True)
    dd["yr"]=pd.to_datetime(dd["day"]).dt.year
    out["book sum ret by coin"]=dd.groupby("coin")["book_return"].agg(["count","sum"])
    out["book sum ret by year"]=dd.groupby("yr")["book_return"].agg(["count","sum"])
    return out

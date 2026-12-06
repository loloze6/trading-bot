def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out={}
    def tday(s,days):
        x=pd.DataFrame({"s":s,"d":days}).groupby("d")["s"].sum()
        return x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan
    H=3
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]
            rng=((b.high-b.low)/c).rolling(30).mean()
            b["fwd"]=c.shift(-H)/c-1
            fc=b["regime_trend"].eq("falling")&b["regime_agitation"].eq("calm")
            fall=b["regime_trend"].eq("falling")
            grp=(fc!=fc.shift()).cumsum()
            b["age"]=fc.groupby(grp).cumcount()+1
            gf=(fall!=fall.shift()).cumsum()
            b["fage"]=fall.groupby(gf).cumcount()+1
            b["censored"]=(grp==grp.iloc[0])  # spell started before window
            b["fcensored"]=(gf==gf.iloc[0])
            b["fc"]=fc
            b["pos"]=np.arange(len(b))
            b["relpos"]=b["pos"]/len(b)
            b["r20s"]=(c/c.shift(20)-1)/rng
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            g=b[(b.pos%H==0)&b.fwd.notna()].copy()
            g["coin"]=coin;g["w"]=w
            rows.append(g)
    d=pd.concat(rows)
    d["ex"]=d["fwd"]-d["coin"].map(d.groupby("coin")["fwd"].mean())
    f=d[d.fc].copy();f["sx"]=-f["ex"]
    res=[]
    for name,sub in [("all",f),("uncensored",f[~f.censored]),("censored",f[f.censored])]:
        for v in ["age","fage","relpos"]:
            x=sub[[v,"sx","day"]].dropna().copy()
            if len(x)<20: continue
            x["q"]=pd.qcut(x[v].rank(method="first"),3,labels=False)
            r={"set":name,"var":v,"n":len(x),"rho":stats.spearmanr(x[v],x.sx)[0],"p_rho":stats.spearmanr(x[v],x.sx)[1]}
            for q in range(3):
                s=x[x.q==q];r[f"m{q}"]=round(s.sx.mean()*100,2);r[f"t{q}"]=round(tday(s.sx,s.day),2)
            res.append(r)
    out["age_terciles"]=pd.DataFrame(res).round(3)
    # per window / coin sign of age slope
    pw=[]
    for (cn,w),s in f.groupby(["coin","w"]):
        if len(s)>=8:
            pw.append({"coin":cn,"w":w,"n":len(s),"rho":stats.spearmanr(s.age,s.sx)[0]})
    out["age_rho_by_coin_window"]=pd.DataFrame(pw).round(3)
    # age vs r20s: does age just proxy depth?
    out["corr_age_r20s"]=f[["age","fage","r20s","relpos"]].corr(method="spearman").round(3)
    # regression sx on age with day-clustered approach: daily sums of (age_z * sx)
    z=(f.age-f.age.mean())/f.age.std()
    out["t_age_slope_daysum"]=tday(z*f.sx,f.day)
    return out

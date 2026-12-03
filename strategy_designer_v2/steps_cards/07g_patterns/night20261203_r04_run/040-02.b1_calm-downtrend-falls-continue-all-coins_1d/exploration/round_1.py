def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=3
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];h=b["high"];l=b["low"];o=b["open"]
            rng=((h-l)/c).rolling(30).mean()
            b["fwd"]=c.shift(-H)/c-1
            b["r1"]=c.pct_change()
            b["r3"]=c/c.shift(3)-1
            b["r10"]=c/c.shift(10)-1
            b["r20"]=c/c.shift(20)-1
            b["s3"]=b["r3"]/rng
            b["s1"]=b["r1"]/rng
            b["s10"]=b["r10"]/rng
            b["s20"]=b["r20"]/rng
            b["clpos"]=(c-l)/(h-l).replace(0,np.nan)
            b["wid"]=((h-l)/c)/rng
            b["dd20"]=c/c.rolling(20).max()-1
            b["dd20s"]=b["dd20"]/rng
            b["up20"]=(c/c.rolling(20).min()-1)/rng
            b["ma50"]=(c/c.rolling(50).mean()-1)/rng
            b["volchg"]=b["volume"]/b["volume"].rolling(30).mean()
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["fc"]=b["regime_trend"].eq("falling")&b["regime_agitation"].eq("calm")
            b["pos"]=np.arange(len(b))
            g=b[(b.pos%H==0)&b.fwd.notna()].copy()
            g["coin"]=coin;g["w"]=w
            rows.append(g)
    d=pd.concat(rows)
    allmean=d.groupby("coin")["fwd"].mean()
    d["ex"]=d["fwd"]-d["coin"].map(allmean)
    f=d[d.fc].copy()
    f["sx"]=-f["ex"]  # short excess
    def tday(s,days):
        x=pd.DataFrame({"s":s,"d":days}).groupby("d")["s"].sum()
        return x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan
    out={}
    out["n_fc_cases"]=len(f)
    out["mean_short_excess_all_fc"]=f.sx.mean()
    out["t_all"]=tday(f.sx,f.day)
    res=[]
    for v in ["s1","s3","s10","s20","clpos","wid","dd20s","up20","ma50","volchg"]:
        x=f[[v,"sx","day"]].dropna()
        x["q"]=pd.qcut(x[v],5,labels=False,duplicates="drop")
        r={"var":v,"rho":stats.spearmanr(x[v],x.sx)[0],"n":len(x)}
        for q in range(5):
            s=x[x.q==q]
            r[f"q{q}"]=round(s.sx.mean()*100,2)
        r["t_q0"]=tday(x[x.q==0].sx,x[x.q==0].day)
        r["t_q4"]=tday(x[x.q==4].sx,x[x.q==4].day)
        res.append(r)
    out["quintiles_short_excess_pct"]=pd.DataFrame(res).round(3)
    out["by_weekday"]=f.groupby("wd").agg(n=("sx","size"),m=("sx","mean")).round(4)
    out["by_year"]=f.groupby("yr").agg(n=("sx","size"),m=("sx","mean")).round(4)
    out["by_coin"]=f.groupby("coin").agg(n=("sx","size"),m=("sx","mean")).round(4)
    out["by_window"]=f.groupby("w").agg(n=("sx","size"),m=("sx","mean")).round(4)
    return out

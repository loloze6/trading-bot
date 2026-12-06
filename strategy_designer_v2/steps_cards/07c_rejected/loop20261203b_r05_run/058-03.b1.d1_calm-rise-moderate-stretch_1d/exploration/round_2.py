def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            sma=c.rolling(20).mean()
            d=(c/sma-1)*100
            z=d/d.rolling(60,min_periods=20).std()
            pp=b.get("debug_info.components.stretch.post_pipeline_value")
            for i in range(len(b)):
                rec={"coin":coin,"w":w,"pos":i,"year":pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "day":pd.Timestamp(b["timestamp"].iloc[i]).floor("D"),
                     "z":z.iloc[i],"pp":pp.iloc[i] if pp is not None else np.nan,
                     "tr":b["regime_trend"].iloc[i],"ag":b["regime_agitation"].iloc[i],"fc":b["forecast"].iloc[i]}
                for h in [5,10]:
                    rec[f"f{h}"]=c.iloc[i+h]/c.iloc[i]-1 if i+h<len(b) else np.nan
                rows.append(rec)
    df=pd.DataFrame(rows)
    out={}
    for h in [5,10]:
        g=df[df.pos%h==0]
        dr=g.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"]=df[f"f{h}"]-df.coin.map(dr)
    rc=df[(df.tr=="rising")&(df.ag=="calm")&df.z.notna()].copy()
    out["pp_vs_z"]=rc[["pp","z"]].dropna().corr().iloc[0,1] if rc.pp.notna().sum()>5 else "na"
    out["pp_over_z_median"]=float((rc.pp/rc.z)[(rc.z>0.2)&rc.pp.notna()].median()) if rc.pp.notna().sum()>5 else "na"
    def dayt(g,col):
        g=g.dropna(subset=[col])
        s=g.groupby("day")[col].sum(); D=len(s); n=len(g)
        m=g[col].mean()
        dev=(g[col]-m).groupby(g.day).sum()
        se=np.sqrt((dev**2).sum()*D/(D-1))/n
        return n,D,m*100,m/se
    res=[]
    for h in [5,10]:
        g=rc[(rc.pos%h==0)&(rc.z>0)].copy()
        g["s"]=g[f"x{h}"]  # long when above
        n,D,m,t=dayt(g,"s"); res.append({"h":h,"set":"above_all","n":n,"days":D,"mean%":m,"t":t})
        g["w_"]=g.z.clip(upper=2)*g[f"x{h}"]
        n,D,m,t=dayt(g,"w_"); res.append({"h":h,"set":"z_weighted","n":n,"days":D,"mean%":m,"t":t})
        gt=g[g.z>1.5]; n,D,m,t=dayt(gt,f"x{h}"); res.append({"h":h,"set":"z>1.5","n":n,"days":D,"mean%":m,"t":t})
        gm=g[g.z<=1.5]; n,D,m,t=dayt(gm,f"x{h}"); res.append({"h":h,"set":"0<z<=1.5","n":n,"days":D,"mean%":m,"t":t})
    out["pooled"]=pd.DataFrame(res)
    g=rc[(rc.pos%5==0)&(rc.z>0)].dropna(subset=["x5"])
    out["above_by_year"]=g.groupby("year").x5.agg(["count","mean"]).assign(mean=lambda x:x["mean"]*100)
    out["above_by_coin"]=g.groupby("coin").x5.agg(["count","mean"]).assign(mean=lambda x:x["mean"]*100)
    out["above_by_window"]=g.groupby("w").x5.agg(["count","mean"]).assign(mean=lambda x:x["mean"]*100)
    g["zb"]=pd.cut(g.z,[0,0.5,1,1.5,2,3,10])
    out["above_by_zbin"]=g.groupby("zb").x5.agg(["count","mean","std"]).assign(mean=lambda x:x["mean"]*100)
    # extreme cases in the test's forecast<0 sense: forecast sign vs outcome
    f=rc[(rc.pos%5==0)].dropna(subset=["x5"])
    f["fs"]=np.sign(f.fc)
    out["by_fc_sign"]=f.groupby("fs").x5.agg(["count","mean"]).assign(mean=lambda x:x["mean"]*100)
    return out

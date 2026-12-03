def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); r=c.pct_change()
            f=pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(len(b))})
            f["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            f["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            f["ra"]=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")).values
            v20=r.rolling(20).std()
            for k in [2,3,5,7,10]:
                f[f"z{k}"]=(c/c.shift(k)-1)/(v20*np.sqrt(k))
            for h in [3,5,7,10]:
                f[f"f{h}"]=c.shift(-h)/c-1
            rows.append(f)
    A=pd.concat(rows,ignore_index=True)
    for h in [3,5,7,10]:
        drift=A[A.pos%h==0].groupby("coin")[f"f{h}"].mean()
        A[f"u{h}"]=-(A[f"f{h}"]-A.coin.map(drift))
    RA=A[A.ra]
    def clt(d,col):
        s=d.groupby("day")[col].apply(lambda x:(x-d[col].mean()).sum())
        G=len(s); se=np.sqrt((s**2).sum()*G/(G-1))/len(d)
        return d[col].mean()/se, G
    out={}
    res=[]
    for k in [2,3,5,7,10]:
        for h in [3,5,7,10]:
            g=RA[RA.pos%h==0][[f"z{k}",f"u{h}","day","win"]].dropna()
            rho,p=stats.spearmanr(g[f"z{k}"],g[f"u{h}"])
            fall=g[g[f"z{k}"]<0].copy()
            # graded: unusual short move weighted by depth
            fall["w"]=-fall[f"z{k}"]
            fall["wu"]=fall[f"u{h}"]*fall["w"]/fall["w"].mean()
            t,G=clt(fall,"wu")
            rho2,p2=stats.spearmanr(fall["w"],fall[f"u{h}"])
            res.append({"k":k,"h":h,"n":len(g),"rho_all":round(rho,3),"p_all":round(p,3),"n_fall":len(fall),"mean_u_fall":round(fall[f"u{h}"].mean(),4),"wmean_u_fall":round(fall.wu.mean(),4),"t_w":round(t,2),"days":G,"rho_depth":round(rho2,3),"p_depth":round(p2,3)})
    out["grid"]=pd.DataFrame(res)
    g=RA[RA.pos%5==0][["z3","u5","win","yr"]].dropna()
    g["q"]=pd.qcut(g.z3,5,labels=False)
    out["z3_quint_u5"]=g.groupby("q")["u5"].agg(["mean","count"]).round(4)
    fall=g[g.z3<0]
    out["fall_depth_by_year"]=fall.groupby("yr").apply(lambda d:pd.Series({"n":len(d),"rho":stats.spearmanr(-d.z3,d.u5)[0] if len(d)>4 else np.nan,"mean_u":d.u5.mean()})).round(3)
    # all regimes comparison
    g2=A[(A.pos%5==0)&(~A.ra)][["z3","u5"]].dropna()
    out["nonRA_rho_z3_u5"]=pd.Series({"rho":stats.spearmanr(g2.z3,g2.u5)[0],"n":len(g2)})
    return out

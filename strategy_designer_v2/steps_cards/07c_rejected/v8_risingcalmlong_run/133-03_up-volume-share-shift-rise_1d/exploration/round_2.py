def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); v=b["volume"].astype(float)
            up=(c>c.shift(1)).astype(float)
            uv=v*up
            d=pd.DataFrame({"coin":coin,"w":w,"wn":int(w[1:]),"pos":np.arange(len(b)),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "inreg":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")})
            for n in [10,20,30]:
                d[f"s{n}"]=uv.rolling(n).sum()/v.rolling(n).sum()
                d[f"u{n}"]=up.rolling(n).mean()
                d[f"r{n}"]=c/c.shift(n)-1
            d["vs30"]=d["s30"]-d["u30"]
            d["vs10"]=d["s10"]-d["u10"]
            for h in [5,10,20]:
                d[f"f{h}"]=c.shift(-h)/c-1
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for h in [5,10,20]:
        m=D[D.pos%h==0].groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"]=D[f"f{h}"]-D["coin"].map(m)
    R=D[D.inreg]
    def clt(g,xs,y):
        g=g.dropna(subset=xs+[y])
        X=np.column_stack([np.ones(len(g))]+[g[x].values for x in xs]);Y=g[y].values
        XtXi=np.linalg.inv(X.T@X);b=XtXi@X.T@Y;e=Y-X@b
        meat=np.zeros((X.shape[1],X.shape[1]))
        for _,idx in g.reset_index(drop=True).groupby("day").groups.items():
            s=(X[idx]*e[idx,None]).sum(0);meat+=np.outer(s,s)
        G=g["day"].nunique();n=len(g);k=X.shape[1]
        V=XtXi@meat@XtXi*G/(G-1)*(n-1)/(n-k)
        return b[1:],b[1:]/np.sqrt(np.diag(V)[1:]),n,G
    res=[]
    for h in [5,10,20]:
        g=R[R.pos%h==0]
        for xs in [["s10"],["s30"],["u10"],["u30"],["vs10"],["vs30"],["s30","u30"],["s30","r30"],["vs30","r30"]]:
            b,t,n,G=clt(g,xs,f"x{h}")
            res.append({"h":h,"x":"+".join(xs),"n":n,"days":G,"b":np.round(b,4).tolist(),"t":np.round(t,2).tolist()})
    out={"clustered":pd.DataFrame(res)}
    g=R[R.pos%10==0].dropna(subset=["x10","s30","u30"]).copy()
    g["early"]=np.where(g.wn<=9,"w1-9","w10-18")
    out["x10_s30_by_half"]=g.groupby("early").apply(lambda x: pd.Series({"n":len(x),"corr_s30":x["s30"].corr(x["x10"]),"corr_vs30":x["vs30"].corr(x["x10"]),"corr_u30":x["u30"].corr(x["x10"])}))
    out["x10_s30_by_coin"]=g.groupby("coin").apply(lambda x: pd.Series({"n":len(x),"corr_s30":x["s30"].corr(x["x10"]),"corr_vs30":x["vs30"].corr(x["x10"])}))
    g5=R[R.pos%5==0].dropna(subset=["x5","s30","vs30"]).copy()
    g5["q"]=pd.qcut(g5["s30"],3,labels=False)
    out["x5_f5_by_s30_terc"]=g5.groupby("q").agg(n=("x5","size"),x5=("x5","mean"),f5=("f5","mean"),pos=("f5",lambda x:(x>0).mean()))
    g5["qv"]=pd.qcut(g5["vs30"],3,labels=False)
    out["x5_by_vs30_terc"]=g5.groupby("qv").agg(n=("x5","size"),x5=("x5","mean"),f5=("f5","mean"))
    g5["qc"]=pd.qcut(g5["s10"]-g5["s30"],3,labels=False)
    out["x5_by_s10minus_s30_terc"]=g5.groupby("qc").agg(n=("x5","size"),x5=("x5","mean"))
    return out

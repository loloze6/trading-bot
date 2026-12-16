def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float); v=b["volume"].astype(float)
            up=(c>c.shift(1)).astype(float)
            uv=(v*up)
            s10=uv.rolling(10).sum()/v.rolling(10).sum()
            s20b=(uv.rolling(20).sum()/v.rolling(20).sum()).shift(10)
            s30=uv.rolling(30).sum()/v.rolling(30).sum()
            r10=c/c.shift(10)-1
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "ts":b["timestamp"],"inreg":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "fc":b["forecast"].astype(float),"chg":s10-s20b,"s10":s10,"s30":s30,"r10":r10,
                "raw":b.get("debug_info.components.upvol_shift.last_history_value")})
            for h in [1,3,5,10,20]:
                d[f"f{h}"]=c.shift(-h)/c-1
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    out={}
    for h in [1,3,5,10,20]:
        D[f"m{h}"]=D.groupby("coin")[f"f{h}"].transform(lambda x: x[D.loc[x.index,"pos"]%h==0].mean())
        D[f"x{h}"]=D[f"f{h}"]-D[f"m{h}"]
    R=D[D.inreg]
    out["raw_vs_chg_corr"]=float(R[["raw","chg"]].dropna().corr().iloc[0,1]) if R["raw"].notna().any() else "na"
    res=[]
    for h in [1,3,5,10,20]:
        g=R[(R.pos%h==0)].dropna(subset=[f"x{h}","chg","s10","s30"])
        for var in ["chg","s10","s30","fc"]:
            sl,ic,r,p,se=stats.linregress(g[var],g[f"x{h}"])
            res.append({"h":h,"var":var,"n":len(g),"corr":round(r,3),"t":round(sl/se,2)})
        res.append({"h":h,"var":"mean_excess","n":len(g),"corr":round(g[f"x{h}"].mean(),4),"t":round(stats.ttest_1samp(g[f"x{h}"],0).statistic,2)})
    out["slopes_inregime"]=pd.DataFrame(res)
    g=R[R.pos%5==0].dropna(subset=["x5","chg","s10"]).copy()
    g["qchg"]=pd.qcut(g["chg"],5,labels=False)
    out["x5_by_chg_quint"]=g.groupby("qchg")["x5"].agg(["count","mean","median",lambda x:(x>-x.mean()*0).mean()])
    g["qs10"]=pd.qcut(g["s10"],5,labels=False)
    out["x5_by_s10_quint"]=g.groupby("qs10")["x5"].agg(["count","mean","median"])
    g10=R[R.pos%10==0].dropna(subset=["x10","s30"]).copy()
    g10["q"]=pd.qcut(g10["s30"],5,labels=False)
    out["x10_by_s30_quint"]=g10.groupby("q")["x10"].agg(["count","mean","median"])
    g["qr"]=pd.qcut(g["r10"],5,labels=False)
    out["x5_by_r10_quint"]=g.groupby("qr")["x5"].agg(["count","mean"])
    out["x5_chg_by_coin"]=g.groupby("coin").apply(lambda x: pd.Series({"n":len(x),"corr":x["chg"].corr(x["x5"]),"mean":x["x5"].mean()}))
    out["x5_chg_by_window"]=g.groupby("w").apply(lambda x: pd.Series({"n":len(x),"corr":x["chg"].corr(x["x5"]),"mean":x["x5"].mean()}))
    # partial: chg after r10
    gg=g.dropna(subset=["r10"])
    import numpy.linalg as la
    X=np.column_stack([np.ones(len(gg)),gg["chg"],gg["s10"],gg["r10"]]);y=gg["x5"].values
    bta,res_,_,_=la.lstsq(X,y,rcond=None);e=y-X@bta;s2=e@e/(len(y)-4);cov=s2*la.inv(X.T@X)
    out["multi_x5"]=pd.DataFrame({"coef":bta,"t":bta/np.sqrt(np.diag(cov))},index=["c","chg","s10","r10"])
    return out

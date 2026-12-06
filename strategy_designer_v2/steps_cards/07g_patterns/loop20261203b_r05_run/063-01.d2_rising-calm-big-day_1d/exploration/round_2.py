def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r1=c.pct_change()
            sd10=r1.rolling(10,min_periods=8).std()
            sd30=r1.rolling(30,min_periods=20).std()
            sd90=r1.rolling(90,min_periods=40).std()
            f=c.shift(-H)/c-1
            d=pd.DataFrame({
                "coin":coin,"win":w,
                "rc":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "vr30":sd30/sd90,"vr10":sd10/sd90,"vr10_30":sd10/sd30,
                "dist_hi20":c/c.rolling(20,min_periods=10).max()-1,
                "dist_hi60":c/c.rolling(60,min_periods=30).max()-1,
                "z10":(c/c.shift(10)-1)/(sd30*np.sqrt(10)),
                "fwd":f,"day":pd.to_datetime(b["timestamp"]).dt.date,
                "year":pd.to_datetime(b["timestamp"]).dt.year})
            d["pos"]=np.arange(len(d))
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    G=A[(A["pos"]%H==0)&A["fwd"].notna()].copy()
    G["fwd_ex"]=G["fwd"]-G.groupby("coin")["fwd"].transform("mean")
    R=G[G["rc"]].copy()
    out={}
    def slope_t(x,y,day):
        X=np.column_stack([np.ones(len(x)),x]);b=np.linalg.lstsq(X,y,rcond=None)[0]
        e=y-X@b;XtXi=np.linalg.inv(X.T@X)
        S=np.zeros((2,2))
        for dd in pd.unique(day):
            m=(day==dd);s=X[m].T@e[m];S+=np.outer(s,s)
        V=XtXi@S@XtXi;return b[1],b[1]/np.sqrt(V[1,1])
    res=[]
    for ft in ["vr30","vr10","vr10_30","dist_hi20","dist_hi60","z10"]:
        x=R[[ft,"fwd_ex","day","win","year"]].dropna()
        xs=(x[ft]-x[ft].mean())/x[ft].std()
        s,t=slope_t(xs.values,x["fwd_ex"].values,x["day"].values)
        # by year sign
        yr=x.groupby("year").apply(lambda g: stats.spearmanr(g[ft],g["fwd_ex"])[0] if len(g)>8 else np.nan)
        res.append({"feat":ft,"n":len(x),"days":x["day"].nunique(),"slope_per_sd":s,"t_day":t,
                    "years_pos":(yr>0).sum(),"years_neg":(yr<0).sum()})
    out["slopes_rc"]=pd.DataFrame(res)
    # joint: vr30 and dist_hi20
    x=R[["vr30","dist_hi20","fwd_ex"]].dropna()
    X=np.column_stack([np.ones(len(x)),(x["vr30"]-x["vr30"].mean())/x["vr30"].std(),(x["dist_hi20"]-x["dist_hi20"].mean())/x["dist_hi20"].std()])
    b,res_,rk,sv=np.linalg.lstsq(X,x["fwd_ex"].values,rcond=None)
    e=x["fwd_ex"].values-X@b;s2=e@e/(len(x)-3);se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
    out["joint_vr30_disthi"]=pd.DataFrame({"coef":b,"t":b/se},index=["c","vr30","dist_hi20"])
    out["corr_vr30_disthi"]=float(x["vr30"].corr(x["dist_hi20"]))
    q=pd.qcut(R["vr30"],4,labels=False)
    out["vr30_quart"]=R.groupby(q)["fwd_ex"].agg(["count","mean","std"])
    q=pd.qcut(R["vr10"],4,labels=False)
    out["vr10_quart"]=R.groupby(q)["fwd_ex"].agg(["count","mean","std"])
    out["vr30_by_coin_rho"]=R.dropna(subset=["vr30"]).groupby("coin").apply(lambda g: stats.spearmanr(g["vr30"],g["fwd_ex"])[0])
    # same in non-rc for contrast
    x=G[~G["rc"]][["vr30","fwd_ex"]].dropna()
    out["vr30_notrc_rho"]=stats.spearmanr(x["vr30"],x["fwd_ex"])[0]
    return out

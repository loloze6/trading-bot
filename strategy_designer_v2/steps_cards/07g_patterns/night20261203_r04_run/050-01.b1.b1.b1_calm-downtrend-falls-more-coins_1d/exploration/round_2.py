def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=5
    rows=[]
    for coin,ws in data["bars"].items():
        frames=[]
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            c=b["close"]; r=c.pct_change()
            sd=r.rolling(30,min_periods=20).std()
            b["s3"]=(c/c.shift(3)-1)/(sd*np.sqrt(3))
            b["s1"]=r/sd
            b["s7"]=(c/c.shift(7)-1)/(sd*np.sqrt(7))
            fc=b["regime_trend"].eq("falling")&b["regime_agitation"].eq("calm")
            run=fc.groupby((fc!=fc.shift()).cumsum()).cumcount()+1
            b["age"]=np.where(fc,run,np.nan)
            # depth: days below 200d not available; use falling trend run length
            ft=b["regime_trend"].eq("falling")
            frun=ft.groupby((ft!=ft.shift()).cumsum()).cumcount()+1
            b["fage"]=np.where(ft,frun,np.nan)
            b["fc"]=fc
            b["fwd"]=c.shift(-H)/c-1
            b["win"]=w
            frames.append(b.iloc[::H])
        G=pd.concat(frames)
        drift=G["fwd"].mean()
        G["um"]=-(G["fwd"]-drift); G["tot"]=-G["fwd"]
        G["coin"]=coin
        G["day"]=pd.to_datetime(G["timestamp"]).dt.floor("D")
        G["year"]=pd.to_datetime(G["timestamp"]).dt.year
        rows.append(G)
    A=pd.concat(rows)
    F=A[A["fc"]&A["fwd"].notna()].copy()
    out={}
    def dayt(x):
        s=x.groupby("day")["um"].sum(); n=len(x); D=len(s)
        m=x["um"].mean()
        dev=x.assign(d=x["um"]-m).groupby("day")["d"].sum()
        se=np.sqrt((dev**2).sum()*D/(D-1))/n
        return m/se, D
    F["age_q"]=pd.qcut(F["age"],4,labels=False,duplicates="drop")
    t=[]
    for q,x in F.groupby("age_q"):
        tt,D=dayt(x); t.append(dict(q=q,amin=x.age.min(),amax=x.age.max(),n=len(x),days=D,mean=x.um.mean(),tot=x.tot.mean(),t=tt))
    out["age_quartiles"]=pd.DataFrame(t)
    # within-window rank correlation of age
    F["age_wr"]=F.groupby(["coin","win"])["age"].rank(pct=True)
    x=F.dropna(subset=["age_wr"])
    out["age_within_window_rho"]=pd.Series(stats.spearmanr(x["age_wr"],x["um"]),index=["rho","p"])
    old=F[F["age"]>F["age"].median()]; young=F[F["age"]<=F["age"].median()]
    out["old_by_window"]=old.groupby("win")["um"].agg(["count","mean"])
    out["old_by_coin"]=old.groupby("coin")["um"].agg(["count","mean"])
    out["old_by_year"]=old.groupby("year")["um"].agg(["count","mean"])
    out["young_by_window"]=young.groupby("win")["um"].agg(["count","mean"])
    out["welch_old_minus_young"]=pd.Series(stats.ttest_ind(old.um,young.um,equal_var=False),index=["t","p"])
    x=F.dropna(subset=["fage"])
    out["fage_rho"]=pd.Series(stats.spearmanr(x["fage"],x["um"]),index=["rho","p"])
    # s3 within old
    for nm,sub in [("all",F),("old",old)]:
        y=sub.dropna(subset=["s3"])
        q=pd.qcut(y["s3"],3,labels=False)
        out["s3_terc_"+nm]=y.groupby(q)["um"].agg(["count","mean"])
    # regression um ~ age + s3
    y=F.dropna(subset=["s3","age"])
    X=np.column_stack([np.ones(len(y)),np.log(y["age"]),y["s3"]])
    beta,res,rk,sv=np.linalg.lstsq(X,y["um"].values,rcond=None)
    e=y["um"].values-X@beta; s2=(e@e)/(len(y)-3); cov=s2*np.linalg.inv(X.T@X)
    out["ols_logage_s3"]=pd.DataFrame({"beta":beta,"t":beta/np.sqrt(np.diag(cov))},index=["c","logage","s3"])
    # book: days in position by age
    return out

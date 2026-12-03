def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"];h=b["high"];l=b["low"];o=b["open"]
            d=pd.DataFrame({"coin":coin,"w":w,"ts":pd.to_datetime(b["timestamp"])})
            d["pos"]=np.arange(len(b))
            rng=(h-l).replace(0,np.nan)
            d["cloc"]=(h-c)/rng
            d["r1"]=c.pct_change()
            d["r20"]=c/c.shift(20)-1
            d["ma20"]=c/c.rolling(20,min_periods=10).mean()-1
            d["ma50"]=c/c.rolling(50,min_periods=25).mean()-1
            d["hi20"]=c/c.rolling(20,min_periods=10).max()-1
            for k in (1,3,5):
                d[f"f{k}"]=c.shift(-k)/c-1
            d["tr"]=b["regime_trend"].values;d["ag"]=b["regime_agitation"].values
            # days since entering choppy calm
            cc=((d.tr=="choppy")&(d.ag=="calm")).astype(int)
            grp=(cc!=cc.shift()).cumsum()
            d["age"]=cc.groupby(grp).cumsum()
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for k in (1,3,5):
        dr=D.groupby("coin")[f"f{k}"].mean()
        D[f"x{k}"]=D[f"f{k}"]-D.coin.map(dr)
    D["day"]=D.ts.dt.floor("D")
    def tday(s,days):
        s=s.dropna();days=days.loc[s.index]
        g=s.groupby(days.values).sum()
        se=np.sqrt((g**2).sum())/len(s)
        return round(s.mean()*100,3), round(s.mean()/se,2), len(s), g.shape[0]
    out={}
    cc=D[(D.tr=="choppy")&(D.ag=="calm")]
    # regime-level mean, grid samples
    reg=[]
    for k in (1,3,5):
        for (tr,ag),s in D[D.pos%k==0].groupby(["tr","ag"]):
            m,t,n,nd=tday(s[f"x{k}"],s.day); reg.append((k,tr,ag,m,t,n))
    out["regime excess by h"]=pd.DataFrame(reg,columns=["h","tr","ag","mean%","t","n"])
    # cc by coin and window
    out["cc x1 by coin"]=cc.groupby("coin").x1.agg(["mean","count"])
    out["cc x1 by window"]=cc.groupby("w").x1.agg(["mean","count"])
    out["cc x1 by year"]=cc.groupby(cc.ts.dt.year).x1.agg(["mean","count"])
    # graded features: spearman within cc, h1,h3,h5
    gr=[]
    for k in (1,3,5):
        s0=cc[cc.pos%k==0]
        for f in ["cloc","r1","r20","ma20","ma50","hi20","age"]:
            s=s0.dropna(subset=[f,f"x{k}"])
            r,p=stats.spearmanr(s[f],s[f"x{k}"])
            gr.append((k,f,round(r,3),round(p,3),len(s)))
    out["spearman cc"]=pd.DataFrame(gr,columns=["h","feat","rho","p","n"])
    # terciles ma50 and age at h1, h5
    tt=[]
    for f in ["ma50","hi20","age","cloc"]:
        for k in (1,5):
            s=cc[cc.pos%k==0].dropna(subset=[f,f"x{k}"])
            q=pd.qcut(s[f].rank(method="first"),3,labels=False)
            for qi in range(3):
                ss=s[q==qi]; m,t,n,nd=tday(ss[f"x{k}"],ss.day); tt.append((f,k,qi,m,t,n))
    out["terciles cc"]=pd.DataFrame(tt,columns=["feat","h","terc","mean%","t","n"])
    # book days
    bd=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            bd.append(d.assign(coin=coin,w=w))
    B=pd.concat(bd)
    out["book ret by window"]=B.groupby("w").book_return.agg(["mean","count"])
    return out

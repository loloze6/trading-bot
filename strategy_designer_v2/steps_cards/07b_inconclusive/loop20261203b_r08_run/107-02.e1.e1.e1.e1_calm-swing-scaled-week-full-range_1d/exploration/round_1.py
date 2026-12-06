import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H=10
    rows=[]
    for coin,ws in data["bars"].items():
        allg=[]
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].values
            n=len(b)
            # recompute raw scaled week
            r=pd.Series(c).pct_change()
            sd=r.rolling(60).std()
            raw=(pd.Series(c)/pd.Series(c).shift(5)-1)/(sd*np.sqrt(5))
            ret20=pd.Series(c)/pd.Series(c).shift(20)-1
            up20=(r>0).rolling(20).mean()
            for i in range(0,n-H,H):
                fr=c[i+H]/c[i]-1
                fr5=c[min(i+5,n-1)]/c[i]-1
                allg.append(fr)
                rows.append(dict(coin=coin,w=w,yr=pd.Timestamp(b.loc[i,"timestamp"]).year,
                    fc=b.loc[i,"forecast"],raw=raw.iloc[i],
                    hist=b.get("debug_info.components.scaled_week.last_history_value",pd.Series([np.nan]*n)).iloc[i],
                    rc=(b.loc[i,"regime_trend"]=="rising") and (b.loc[i,"regime_agitation"]=="calm"),
                    fr=fr,fr5=fr5,ret20=ret20.iloc[i],up20=up20.iloc[i]))
        m=np.mean(allg)
        for d in rows:
            if d["coin"]==coin: d["ex"]=d["fr"]-m
    df=pd.DataFrame(rows)
    rc=df[df.rc].copy()
    out={}
    out["n_rc"]=len(rc)
    def slope(d,x,y="ex"):
        d=d[[x,y]].dropna()
        if len(d)<5: return pd.Series({"n":len(d)})
        s=stats.linregress(d[x],d[y])
        return pd.Series({"n":len(d),"slope":s.slope,"t":s.slope/s.stderr,"meanex":d[y].mean()})
    out["by_coin"]=rc.groupby("coin").apply(lambda d:slope(d,"fc"))
    out["by_year"]=rc.groupby("yr").apply(lambda d:slope(d,"fc"))
    out["raw_slope_all"]=slope(rc,"raw")
    out["hist_slope_all"]=slope(rc,"hist")
    rc["rawq"]=pd.qcut(rc["raw"],5,labels=False)
    out["raw_quintile"]=rc.groupby("rawq").agg(n=("ex","size"),raw=("raw","mean"),ex=("ex","mean"),fr=("fr","mean"),fr5=("fr5","mean"))
    rc["fcpos"]=rc.fc>0
    out["fc_pos_vs0"]=rc.groupby("fcpos").agg(n=("ex","size"),ex=("ex","mean"),sd=("ex","std"))
    out["up20_slope"]=slope(rc,"up20")
    rc["upq"]=pd.qcut(rc["up20"].rank(method="first"),4,labels=False)
    out["up20_quart"]=rc.groupby("upq").agg(n=("ex","size"),up=("up20","mean"),r20=("ret20","mean"),ex=("ex","mean"))
    # up20 controlling ret20
    d=rc[["ex","up20","ret20"]].dropna()
    X=np.column_stack([np.ones(len(d)),d.up20,d.ret20])
    b,res,_,_=np.linalg.lstsq(X,d.ex,rcond=None)
    e=d.ex-X@b; s2=(e**2).sum()/(len(d)-3); cov=s2*np.linalg.inv(X.T@X)
    out["multi_up20_ret20"]=pd.Series({"b_up":b[1],"t_up":b[1]/np.sqrt(cov[1,1]),"b_r20":b[2],"t_r20":b[2]/np.sqrt(cov[2,2]),"n":len(d)})
    return out

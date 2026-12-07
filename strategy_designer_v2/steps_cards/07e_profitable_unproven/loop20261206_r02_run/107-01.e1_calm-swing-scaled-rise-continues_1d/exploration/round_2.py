import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            v=b["postRebalance_total_value"].astype(float)
            b["bk"]=v.shift(-1)/v-1
            dr=c/c.shift(1)-1
            b["cr"]=c.shift(-1)/c-1
            b["up20"]=(dr>0).astype(float).rolling(20).mean()
            b["r20"]=c/c.shift(20)-1
            b["r5"]=c/c.shift(5)-1
            b["r10"]=c/c.shift(10)-1
            b["bigshare"]=dr.rolling(20).apply(lambda x: x.max()/np.abs(x).sum() if np.abs(x).sum()>0 else np.nan,raw=True)
            b["hi20"]=c/c.rolling(20).max()-1
            b["raw"]=b.get("debug_info.components.swing_rise.last_history_value")
            b["pos"]=b["postRebalance_current_allocation"].astype(float)
            for h in [5,10]:
                b[f"f{h}"]=c.shift(-h)/c-1
            b["i"]=np.arange(len(b)); b["coin"]=coin; b["w"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            # regime age
            rcm=((b.regime_trend=="rising")&(b.regime_agitation=="calm")).astype(int)
            grp=(rcm!=rcm.shift()).cumsum()
            b["age"]=rcm.groupby(grp).cumsum()
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    for h in [5,10]:
        g=d[d["i"]%h==0].groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"]=d[f"f{h}"]-d["coin"].map(g)
    rc=d[(d.regime_trend=="rising")&(d.regime_agitation=="calm")].copy()
    out={}
    def clust_t(s,col):
        s=s.dropna(subset=[col])
        dd=(s[col]-s[col].mean()).groupby(s.day).sum()
        se=np.sqrt((dd**2).sum())/len(s)
        return s[col].mean()/se if se>0 else np.nan
    for h in [5,10]:
        s=rc[(rc["i"]%h==0)].copy()
        y=f"x{h}"
        res={}
        for feat in ["raw","r20","r10","r5","up20","bigshare","hi20","age"]:
            t=s.dropna(subset=[feat,y])
            if len(t)<30: continue
            q=pd.qcut(t[feat].rank(method="first"),4,labels=["q1","q2","q3","q4"])
            m=t.groupby(q)[y].mean()*100
            sl=stats.linregress(t[feat],t[y])
            rho=stats.spearmanr(t[feat],t[y])[0]
            res[feat]=pd.Series({"n":len(t),"rho":rho,"slope_t":sl.slope/sl.stderr,"q1%":m["q1"],"q2%":m["q2"],"q3%":m["q3"],"q4%":m["q4"],"q4-q1_t":stats.ttest_ind(t[q=="q4"][y],t[q=="q1"][y],equal_var=False)[0]})
        out[f"features_h{h}"]=pd.DataFrame(res).T.round(3)
    # up-share among positive r20 only (brief's comparison at same trend)
    s=rc[(rc["i"]%10==0)&(rc.r20>0)].dropna(subset=["up20","x10","r20"]).copy()
    X=np.column_stack([np.ones(len(s)),s.r20,s.up20])
    beta,res_,_,_=np.linalg.lstsq(X,s.x10,rcond=None)
    e=s.x10-X@beta
    XtXi=np.linalg.inv(X.T@X)
    sc=pd.DataFrame(X*e.values[:,None]).groupby(s.day.values).sum().values
    V=XtXi@(sc.T@sc)@XtXi
    out["x10_on_r20_up20_posr20"]=pd.Series({"n":len(s),"b_r20":beta[1],"t_r20":beta[1]/np.sqrt(V[1,1]),"b_up20":beta[2],"t_up20":beta[2]/np.sqrt(V[2,2])}).round(4)
    # sign of r20 at 10d grid, clustered
    s=rc[rc["i"]%10==0].dropna(subset=["r20","x10"]).copy()
    out["r20_sign_x10"]=pd.DataFrame({k:pd.Series({"n":len(g),"mean%":g.x10.mean()*100,"t_clust":clust_t(g,"x10")}) for k,g in s.groupby(s.r20>0)}).T.round(3)
    # book by regime age bins
    rb=rc.dropna(subset=["bk"])
    ab=pd.cut(rb.age,[0,20,40,80,1000])
    out["book_by_age"]=rb.groupby(ab).apply(lambda x: pd.Series({"coindays":len(x),"bk_bps":x.bk.mean()*1e4,"cr_bps":x.cr.mean()*1e4,"pos":x.pos.mean()})).round(2)
    # top 20 book coin-days: features
    top=rb.sort_values("bk",ascending=False).head(30)
    out["top30_bookdays"]=pd.Series({"mean_bk%":top.bk.mean()*100,"share_BTC_ETH":top.coin.isin(["BTCUSD","ETHUSD"]).mean(),"mean_up20":top.up20.mean(),"all_up20":rb.up20.mean(),"mean_r20":top.r20.mean(),"all_r20":rb.r20.mean(),"mean_pos":top.pos.mean()}).round(3)
    return out

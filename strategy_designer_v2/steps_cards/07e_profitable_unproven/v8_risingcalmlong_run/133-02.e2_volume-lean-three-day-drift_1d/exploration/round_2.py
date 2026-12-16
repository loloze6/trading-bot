def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for c,wd in data["bars"].items():
        for w,b in wd.items():
            b=b.copy().reset_index(drop=True)
            b["w"]=w; b["coin"]=c
            b["inreg"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            for h in (1,3,5,10):
                b[f"f{h}"]=b["close"].shift(-h)/b["close"]-1
            d=b["close"].diff()
            up=(d>0).astype(float); dn=(d<0).astype(float)
            vu=(b["volume"]*up).rolling(20).sum(); vd=(b["volume"]*dn).rolling(20).sum()
            nu=up.rolling(20).sum(); nd=dn.rolling(20).sum()
            b["lean"]=np.log((vu/nu)/(vd/nd))
            b["vshare"]=vu/(vu+vd)
            b["upcnt"]=nu
            b["ret20"]=b["close"]/b["close"].shift(20)-1
            b["ret5"]=b["close"]/b["close"].shift(5)-1
            b["volz"]=np.log(b["volume"]/b["volume"].rolling(20).mean())
            b["dayup"]=(d>0).astype(int)
            b["pos"]=np.arange(len(b))
            b["alloc"]=b["postRebalance_current_allocation"]
            b["bret"]=b["postRebalance_total_value"].shift(-1)/b["postRebalance_total_value"]-1
            rows.append(b)
    A=pd.concat(rows,ignore_index=True)
    out={}
    R=A[A.inreg]
    out["corr_states"]=R[["lean","vshare","upcnt","ret20","ret5","volz"]].corr().round(2)
    res=[]
    for h in (3,5,10):
        col=f"f{h}"
        G=A[A.inreg&(A.pos%h==0)].dropna(subset=[col,"lean","ret20","upcnt","vshare","volz","ret5"]).copy()
        mh=A[A.pos%h==0].groupby("coin")[col].mean()
        G["ex"]=G[col]-G.coin.map(mh)
        def tv(cols):
            X=np.column_stack([np.ones(len(G))]+[(G[c]-G[c].mean())/G[c].std() for c in cols])
            beta,_,_,_=np.linalg.lstsq(X,G.ex.values,rcond=None)
            e=G.ex.values-X@beta; s2=e@e/(len(G)-X.shape[1])
            se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
            return beta[1:]/se[1:]
        r={"h":h,"n":len(G)}
        for c in ["lean","vshare","ret20","upcnt","volz","ret5"]:
            r["t_"+c]=tv([c])[0]
        t=tv(["lean","ret20","upcnt"]); r["lean|ctl"]=t[0]; r["ret20|ctl"]=t[1]; r["upcnt|ctl"]=t[2]
        t=tv(["vshare","ret20"]); r["vsh|ret20"]=t[0]; r["ret20|vsh"]=t[1]
        t=tv(["volz","ret20"]); r["volz|ret20"]=t[0]
        res.append(pd.Series(r))
    out["single_and_joint_t"]=pd.DataFrame(res).round(2)
    # 3d grid: lean x ret20 halves
    G=A[A.inreg&(A.pos%3==0)].dropna(subset=["f3","lean","ret20"]).copy()
    mh=A[A.pos%3==0].groupby("coin")["f3"].mean(); G["ex"]=G.f3-G.coin.map(mh)
    G["lh"]=G.lean>G.lean.median(); G["rh"]=G.ret20>G.ret20.median()
    out["lean_x_ret20_ex3pct"]=G.groupby(["rh","lh"])["ex"].agg(["count","mean"]).assign(mean=lambda x:x["mean"]*100)
    # volz on up vs down signal day, 3d
    G["vh"]=G.volz>0
    out["dayup_x_volz_ex3pct"]=G.groupby(["dayup","vh"])["ex"].agg(["count","mean"]).assign(mean=lambda x:x["mean"]*100)
    # book: lean by coin t (3d grid)
    out["lean_t_by_coin_h3"]=G.groupby("coin").apply(lambda d: pd.Series({"n":len(d),"t":stats.linregress(d.lean,d.ex).slope/stats.linregress(d.lean,d.ex).stderr if len(d)>10 else np.nan}))
    # book without its best 5% regime days
    B=A[A.inreg&A.bret.notna()]
    s=B.bret.sort_values(ascending=False)
    k=max(1,len(s)//20)
    out["book_trim"]=pd.Series({"mean_bps":s.mean()*1e4,"mean_wo_top5pct_bps":s.iloc[k:].mean()*1e4,"share_top5pct_of_sum":s.head(k).sum()/s.sum(),
        "mean_wo_ETH_bps":B[B.coin!="ETHUSD"].bret.mean()*1e4,"mean_wo_w4_w16_bps":B[~B.w.isin(["w4","w16"])].bret.mean()*1e4})
    return out

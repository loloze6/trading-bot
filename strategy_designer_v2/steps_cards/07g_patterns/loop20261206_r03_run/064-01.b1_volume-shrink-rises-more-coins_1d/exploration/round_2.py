def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    def grid_build(H):
        rows=[];drift={}
        for coin,wins in data["bars"].items():
            allr=[]
            for w,b in wins.items():
                c=b["close"].values; idx=np.arange(0,len(b)-H,H)
                allr+=list(c[idx+H]/c[idx]-1)
            drift[coin]=np.mean(allr) if allr else np.nan
            for w,b in wins.items():
                b=b.reset_index(drop=True); c=b["close"]; v=b["volume"]
                inreg=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")).astype(int)
                # age of current in-regime period (days), within window
                grp=(inreg!=inreg.shift()).cumsum()
                age=inreg.groupby(grp).cumcount()+1
                f=pd.DataFrame({
                    "age":age.where(inreg==1),
                    "r60":c/c.shift(60)-1,
                    "dh60":c/c.rolling(60).max()-1,
                    "dma50":c/c.rolling(50).mean()-1,
                    "vr":b.get("debug_info.components.vol_shrink.last_history_value"),
                    "r20":c/c.shift(20)-1,
                    "dh20":c/c.rolling(20).max()-1,
                    "fwd":c.shift(-H)/c-1,
                    "inreg":inreg==1,
                    "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                })
                f["coin"]=coin
                rows.append(f.iloc[np.arange(0,len(f)-H,H)])
        D=pd.concat(rows); D["ex"]=D["fwd"]-D["coin"].map(drift)
        return D[D.inreg].dropna(subset=["ex"])
    def clt(x,col):
        s=x.groupby("day")[col].sum(); n=len(x)
        m=x[col].mean(); dev=(x[col]-m)
        sd=dev.groupby(x["day"]).sum()
        G=len(sd); se=np.sqrt((sd**2).sum()*G/(G-1))/n
        return m/se
    def tq(R,col,q=4):
        x=R.dropna(subset=[col]).copy()
        x["qq"]=pd.qcut(x[col].rank(method="first"),q,labels=False)
        g=x.groupby("qq")["ex"].agg(["count","mean"])
        g["t_day"]=[clt(x[x.qq==k],"ex") for k in g.index]
        g["xmean"]=x.groupby("qq")[col].mean()
        sp=stats.spearmanr(x[col],x["ex"])
        g.loc["rho"]=[len(x),sp[0],np.nan,sp[1]]
        return g.round(4)
    for H in [5,10]:
        R=grid_build(H)
        out[f"n_H{H}"]=len(R)
        for col in ["age","r60","dh60","dma50","dh20"]:
            out[f"H{H}_{col}"]=tq(R,col)
        # vr within r20 halves
        x=R.dropna(subset=["vr","r20"]).copy()
        x["hi_r20"]=x["r20"]>x["r20"].median()
        out[f"H{H}_vr_rho_by_r20half"]=x.groupby("hi_r20").apply(lambda z: pd.Series({"n":len(z),"rho":stats.spearmanr(z["vr"],z["ex"])[0],"p":stats.spearmanr(z["vr"],z["ex"])[1]})).round(4)
    # book's largest daily gains/losses: preceding coin features
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True); c=b["close"]
            pv=b["postRebalance_total_value"]
            br=pv.pct_change()
            rows.append(pd.DataFrame({"br":br,"alloc_prev":b["postRebalance_current_allocation"].shift(),
                "r5p":(c/c.shift(5)-1).shift(),"vrp":b.get("debug_info.components.vol_shrink.last_history_value").shift()}))
    B=pd.concat(rows).dropna(subset=["br"]); B=B[B["alloc_prev"].abs()>0]
    B["q"]=pd.qcut(B["br"].rank(method="first"),10,labels=False)
    out["book_deciles_context"]=B.groupby("q")[["br","alloc_prev","r5p","vrp"]].mean().round(4)
    out["share_long"]=(B["alloc_prev"]>0).mean()
    return out

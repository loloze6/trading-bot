def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out={}
    allb=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            b["coin"]=coin; b["w"]=w; b["i"]=np.arange(len(b))
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["reg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            r=b["close"].pct_change()
            for p in [14,30,60]:
                b[f"r{p}"]=b["close"]/b["close"].shift(p)-1
            b["ssr"]=b["r14"]/(r.rolling(30).std()*np.sqrt(14))
            b["ssr30"]=b["r30"]/(r.rolling(30).std()*np.sqrt(30))
            for h in [7,14]:
                b[f"f{h}"]=b["close"].shift(-h)/b["close"]-1
            b["contrib"]=b["postRebalance_current_allocation"]*(b["close"].shift(-1)/b["close"]-1)
            allb.append(b)
    d=pd.concat(allb,ignore_index=True)
    # contributions concentration by coin x window
    rg=d[d.reg]
    out["contrib by coin, window (top)"]=rg.groupby(["coin","w"]).contrib.sum().sort_values(ascending=False).head(12)
    out["contrib excl XRP w13-w14"]=pd.Series({"all":rg.contrib.sum(),"excl":rg[~((rg.coin=="XRPUSD")&rg.w.isin(["w13","w14"]))].contrib.sum()})
    for h in [7,14]:
        grid=d[d.i%h==0].dropna(subset=[f"f{h}"])
        drift=grid.groupby("coin")[f"f{h}"].mean()
        g=grid[grid.reg].copy()
        g["ex"]=g[f"f{h}"]-g.coin.map(drift)
        res={}
        for s in ["ssr","ssr30","r14","r30","r60"]:
            x=g.dropna(subset=[s])
            rho,p=stats.spearmanr(x[s],x.ex)
            top=x[x[s]>x[s].median()].ex; bot=x[x[s]<=x[s].median()].ex
            pos=x[x[s]>0].ex
            res[s]={"n":len(x),"spearman":rho,"p":p,"top-bot":top.mean()-bot.mean(),"t_tb":stats.ttest_ind(top,bot,equal_var=False).statistic,"pos_mean":pos.mean(),"t_pos":stats.ttest_1samp(pos,0).statistic,"n_pos":len(pos)}
        out[f"grid h{h}: signals vs excess"]=pd.DataFrame(res).T
        x=g.dropna(subset=["r30"]).copy(); x["q"]=pd.qcut(x.r30,4,labels=False)
        out[f"grid h{h}: r30 quartiles"]=x.groupby("q").agg(n=("ex","size"),r30=("r30","mean"),ex=("ex","mean"),t=("ex",lambda v:stats.ttest_1samp(v,0).statistic))
        x["upper"]=x.r30>x.r30.median()
        out[f"grid h{h}: r30 upper-lower by coin"]=x.groupby(["coin","upper"]).ex.mean().unstack()
        out[f"grid h{h}: r30 upper-lower by year"]=x.groupby(["year","upper"]).ex.agg(["mean","size"]).unstack()
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    frames=[];allfwd={}
    for coin, wins in data["bars"].items():
        fw=[]
        for w, b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"]; v=b["volume"]
            b["pos"]=np.arange(len(b))
            b["fwd"]=c.shift(-H)/c-1
            b["r1"]=c/c.shift(1)-1
            hi10=b["high"].rolling(10).max(); lo10=b["low"].rolling(10).min()
            b["pos10"]=(c-lo10)/(hi10-lo10)
            b["dd10"]=c/hi10-1
            b["ma20d"]=c/c.rolling(20).mean()-1
            b["v1_20"]=np.log(v/v.rolling(20).mean())
            b["raw"]=b["debug_info.components.pullback_volume_fade.last_history_value"]
            # own pullback volume ratio: days since 10d high
            idx=b["high"].rolling(10).apply(lambda x: 9-np.argmax(x),raw=True)
            b["since_hi"]=idx
            b["coin"]=coin;b["w"]=w
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            fw.append(b["fwd"][b.pos%H==0].dropna())
            frames.append(b)
        allfwd[coin]=pd.concat(fw).mean()
    df=pd.concat(frames)
    df["ex"]=df["fwd"]-df["coin"].map(allfwd)
    rc=df[(df.regime_trend=="rising")&(df.regime_agitation=="calm")].dropna(subset=["fwd"])
    out={}
    # robustness across grid offsets
    res=[]
    for col in ["pos10","dd10","r1","ma20d","raw","v1_20"]:
        for off in range(H):
            d=rc[(rc.pos%H)==off].dropna(subset=[col])
            if len(d)<30: continue
            rho=stats.spearmanr(d[col],d.ex).correlation
            q=d[col].quantile([1/3,2/3]).values
            top=d[d[col]>=q[1]].ex; bot=d[d[col]<=q[0]].ex
            res.append({"col":col,"off":off,"n":len(d),"rho":rho,"top_ex":top.mean(),"bot_ex":bot.mean(),
                        "t":stats.ttest_ind(top,bot,equal_var=False).statistic})
    out["offsets"]=pd.DataFrame(res).round(4)
    # pos10 by window (grid 0), top third minus bottom third
    d=rc[rc.pos%H==0].dropna(subset=["pos10"]).copy()
    d["bin"]=pd.qcut(d.pos10,3,labels=False)
    out["pos10_by_window"]=d.groupby(["w","bin"]).ex.mean().unstack().round(4)
    out["pos10_by_coin"]=d.groupby(["coin","bin"]).ex.mean().unstack().round(4)
    # theme: within pullbacks (dd10<0), volume of last day vs 20d, split by depth
    p=rc[(rc.pos%H==0)&(rc.dd10<0)].dropna(subset=["v1_20","dd10"]).copy()
    p["depth"]=pd.qcut(p.dd10,2,labels=["deep","shallow"])
    p["volb"]=pd.qcut(p.v1_20,2,labels=["light","heavy"])
    out["depth_x_vol"]=p.groupby(["depth","volb"]).ex.agg(["size","mean"]).round(4)
    # book: daily returns rc days, largest gains/losses context
    dl=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.copy();b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["br"]=b["postRebalance_total_value"].pct_change()
            b["alloc"]=b["postRebalance_current_allocation"]
            dl.append(b[["br","alloc","regime_trend","regime_agitation"]].assign(coin=coin))
    bk=pd.concat(dl).dropna()
    bk=bk[(bk.regime_trend=="rising")&(bk.regime_agitation=="calm")]
    out["book_in_rc"]={"n":len(bk),"mean_br":bk.br.mean(),"share_pos":(bk.alloc.abs()>0).mean()}
    return out

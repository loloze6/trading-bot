def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        g10=[]
        for w,b in wins.items():
            c=b["close"].reset_index(drop=True)
            idx=np.arange(0,len(c)-10,10)
            g10.append((c.shift(-10)/c-1).iloc[idx])
        drift10=pd.concat(g10).dropna().mean()
        sd10=pd.concat(g10).dropna().std()
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"]; dr=c.pct_change()
            df=pd.DataFrame({"coin":coin,"w":w,"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year":pd.to_datetime(b["timestamp"]).dt.year,
                "reg":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "s5":(c/c.shift(5)-1)/(dr.rolling(30).std()*np.sqrt(5)),
                "r5":c/c.shift(5)-1,
                "f5":c.shift(-5)/c-1,"f10":c.shift(-10)/c-1,"f20":c.shift(-20)/c-1,
                "drift10":drift10,"sd10":sd10})
            df=df.iloc[np.arange(0,len(df),10)]
            rows.append(df)
    d=pd.concat(rows)
    d=d[d.reg].dropna(subset=["s5","f10"])
    d["ex10"]=d.f10-d.drift10
    out={}
    def dayt(x,col):
        s=x.groupby("day")[col].apply(lambda v:(v-x[col].mean()).sum())
        se=np.sqrt((s**2).sum())/len(x)
        return pd.Series({"n":len(x),"days":x.day.nunique(),"mean_bps":x[col].mean()*1e4,"t_day":x[col].mean()/se if se>0 else np.nan})
    d["q"]=pd.qcut(d.s5.rank(method="first"),5,labels=False)
    out["grid_s5_quint"]=d.groupby("q").apply(lambda x:pd.concat([pd.Series({"s5":x.s5.mean(),"f5_bps":x.f5.mean()*1e4,"f20_bps":x.f20.mean()*1e4}),dayt(x,"ex10")]))
    up=d[d.s5>0].copy(); dn=d[d.s5<=0].copy()
    out["up_long_ex10"]=dayt(up,"ex10")
    out["down_short_ex10"]=dayt(dn.assign(neg=-dn.ex10),"neg")
    # graded within rises: strength ex10/sd10 weighted by s5
    up["prod"]=up.s5*up.ex10
    out["up_graded_s5xex10"]=dayt(up,"prod")
    up["str"]=up.ex10/up.sd10
    out["up_corr_s5_ex10"]=pd.Series({"spearman":stats.spearmanr(up.s5,up.ex10).correlation,"pearson":stats.pearsonr(up.s5,up.ex10)[0],"strength_mean":up["str"].mean(),"n":len(up)})
    up["hq"]=pd.qcut(up.s5.rank(method="first"),3,labels=False)
    out["up_terciles_by_year"]=up.groupby(["year","hq"]).ex10.agg(["size",lambda x:x.mean()*1e4]).unstack()
    out["up_by_coin"]=up.groupby("coin").agg(n=("ex10","size"),ex10_bps=("ex10",lambda x:x.mean()*1e4),corr=("s5",lambda x:np.nan))
    out["up_by_coin"]["corr"]=up.groupby("coin").apply(lambda x:stats.spearmanr(x.s5,x.ex10).correlation if len(x)>4 else np.nan)
    out["up_by_window"]=up.groupby("w").agg(n=("ex10","size"),ex10_bps=("ex10",lambda x:x.mean()*1e4),s5=("s5","mean"))
    # whole regime: holding vs drift
    out["regime_grid_all"]=dayt(d,"ex10")
    return out

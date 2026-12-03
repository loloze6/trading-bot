def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            b["reg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            v=b["postRebalance_total_value"]
            b["bret"]=v.shift(-1)/v-1
            b["cret"]=b["close"].shift(-1)/b["close"]-1
            b["pos"]=b["postRebalance_current_allocation"]
            b["fc"]=b["forecast"]
            for h in [3,7,14,30]:
                b[f"f{h}"]=b["close"].shift(-h)/b["close"]-1
            # swing-scaled 14d return recomputed
            r=b["close"].pct_change()
            b["ssr"]=(b["close"]/b["close"].shift(14)-1)/(r.rolling(30).std()*np.sqrt(14))
            b["ret30"]=b["close"]/b["close"].shift(30)-1
            b["coin"]=coin; b["w"]=w; b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","w","year","reg","bret","cret","pos","fc","f3","f7","f14","f30","ssr","ret30"]].dropna(subset=["bret","cret"]))
    d=pd.concat(rows,ignore_index=True)
    coin_mean=d.groupby("coin")["cret"].mean()
    d["drift"]=d["coin"].map(coin_mean)
    rg=d[d.reg]
    out={}
    out["n regime coin-days, share in pos"]=pd.Series({"n":len(rg),"inpos":(rg.pos.abs()>1e-6).mean(),"mean_pos":rg.pos.mean()})
    tot=rg.bret.sum()
    out["by coin"]=rg.groupby("coin").agg(n=("bret","size"),bret_mean_bps=("bret",lambda x:x.mean()*1e4),bret_sum=("bret","sum"),cret_mean_bps=("cret",lambda x:x.mean()*1e4),pos=("pos","mean"))
    out["by window"]=rg.groupby("w").agg(n=("bret","size"),bret_sum=("bret","sum"),cret_mean_bps=("cret",lambda x:x.mean()*1e4),pos=("pos","mean"))
    out["by year"]=rg.groupby("year").agg(n=("bret","size"),bret_sum=("bret","sum"),cret_mean_bps=("cret",lambda x:x.mean()*1e4))
    mkt=(rg.pos*rg.drift).sum(); timing=(rg.pos*(rg.cret-rg.drift)).sum()
    out["decomp sums (pos*drift, pos*excess, book)"]=pd.Series({"market":mkt,"timing":timing,"book":tot,"gross_pos_cret":(rg.pos*rg.cret).sum()})
    ip=rg[rg.pos.abs()>1e-6]
    # contribution concentration
    c=(ip.pos*ip.cret).sort_values(ascending=False)
    out["top contributions"]=pd.Series({"n_inpos":len(c),"top10_sum":c.head(10).sum(),"top20_sum":c.head(20).sum(),"all":c.sum(),"top5% sum":c.head(int(len(c)*0.05)).sum()})
    # regime days: forward returns by ssr bucket (non-overlapping 7 grid not available here; just report means)
    g=rg.dropna(subset=["ssr","f7"]).copy()
    g["q"]=pd.qcut(g.ssr,5,labels=False)
    out["regime days: fwd by ssr quintile"]=g.groupby("q").agg(n=("f7","size"),ssr=("ssr","mean"),f3=("f3","mean"),f7=("f7","mean"),f14=("f14","mean"),f30=("f30","mean"),pos=("pos","mean"))
    g2=rg.dropna(subset=["ret30","f7"]).copy()
    g2["q"]=pd.qcut(g2.ret30,5,labels=False)
    out["regime days: fwd by 30d ret quintile"]=g2.groupby("q").agg(n=("f7","size"),r30=("ret30","mean"),f7=("f7","mean"),f14=("f14","mean"),pos=("pos","mean"))
    # in position vs not
    out["in pos vs flat next-day coin ret bps"]=rg.assign(inp=rg.pos.abs()>1e-6).groupby("inp").agg(n=("cret","size"),cret=("cret",lambda x:x.mean()*1e4),excess=("cret",lambda x:(x-rg.loc[x.index,"drift"]).mean()*1e4),t=("cret",lambda x:stats.ttest_1samp(x,0).statistic))
    out["coin drift bps"]=coin_mean*1e4
    return out

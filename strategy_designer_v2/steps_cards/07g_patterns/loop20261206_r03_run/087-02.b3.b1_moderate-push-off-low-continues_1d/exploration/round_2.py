def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out={}
    recs=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];r=c.pct_change();sd=r.rolling(30).std()
            b["push"]=(c-c.rolling(3).min())/c.rolling(3).min()/sd
            b["dhi20"]=(c/c.rolling(20).max()-1)/sd
            b["dhi10"]=(c/c.rolling(10).max()-1)/sd
            b["dhi5"]=(c/c.rolling(5).max()-1)/sd
            b["r3s"]=(c/c.shift(3)-1)/(sd*np.sqrt(3))
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"]=pd.to_datetime(b["timestamp"]).dt.year
            b["coin"]=coin;b["win"]=w;b["pos"]=np.arange(len(b))
            for H in [1,3,5,10]:
                b["f%d"%H]=c.shift(-H)/c-1
            b["usd"]=sd
            recs.append(b)
    d=pd.concat(recs,ignore_index=True)
    for H in [3,5,10]:
        d["ex%d"%H]=d["f%d"%H]-d.groupby("coin")["f%d"%H].transform(lambda s:s[d.loc[s.index,"pos"]%H==0].mean())
    ra=d[(d.regime_trend=="rising")&(d.regime_agitation=="agitated")]
    def summ(g,f,H):
        x=g[g.pos%H==0][[f,"ex%d"%H,"coin","yr","timestamp"]].dropna()
        q=pd.qcut(x[f],5,labels=False,duplicates="drop")
        res=x.groupby(q)["ex%d"%H].agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))])
        rho=stats.spearmanr(x[f],x["ex%d"%H])
        res.loc["rho"]=[rho[0],len(x),rho[1]]
        return res
    for f in ["dhi20","dhi10","dhi5","push"]:
        for H in [3,5,10]:
            out[f"{f}_H{H}"]=summ(ra,f,H)
    # dhi20 top quintile by coin and year, H3 and H10
    for H in [3,10]:
        x=ra[ra.pos%H==0][["dhi20","ex%d"%H,"coin","yr"]].dropna()
        x["top"]=x["dhi20"]>=x["dhi20"].quantile(0.8)
        out[f"dhi20top_coin_H{H}"]=x.groupby(["coin","top"])["ex%d"%H].agg(["mean","count"]).unstack()
        out[f"dhi20top_yr_H{H}"]=x.groupby(["yr","top"])["ex%d"%H].agg(["mean","count"]).unstack()
    # spikes above cap: what follows
    x=ra[ra.pos%3==0][["push","ex3"]].dropna()
    x["band"]=pd.cut(x["push"],[-0.01,0.001,0.866,1.732,2.6,100])
    out["push_bands_H3"]=x.groupby("band")["ex3"].agg(["mean","count",lambda s:s.mean()/s.std()*np.sqrt(len(s))])
    # book: largest gain/loss days, what preceded
    dd=[]
    for coin,ws in data["days"].items():
        for w,t in ws.items():
            t=t.copy();t["coin"]=coin;dd.append(t)
    dd=pd.concat(dd)
    bk=dd.groupby("day")[["book_return","coin_return"]].mean().dropna()
    bk=bk[bk.book_return!=0]
    out["book_days"]=len(bk)
    out["book_mean_bps"]=bk.book_return.mean()*1e4
    q=bk.book_return.abs().quantile(0.9)
    out["share_gain_top10pct_days"]=bk.book_return[bk.book_return.abs()>=q].sum()/bk.book_return.sum()
    # trades
    tr=pd.concat([t.assign(coin=c) for c,ws in data["trades"].items() for w,t in ws.items()])
    tr["dur_d"]=tr.duration_minutes/1440
    out["trades"]=pd.Series({"n":len(tr),"mean_net":tr.net_profit_loss_percent.mean(),"median_dur_d":tr.dur_d.median(),"win":(tr.net_profit_loss_percent>0).mean(),
        "t_net":stats.ttest_1samp(tr.net_profit_loss_percent,0).statistic})
    return out

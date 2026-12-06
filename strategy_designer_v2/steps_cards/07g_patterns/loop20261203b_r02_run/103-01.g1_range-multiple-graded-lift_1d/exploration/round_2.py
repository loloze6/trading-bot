def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    def build(H):
        rows=[]; drift={}
        for coin,ws in data["bars"].items():
            allr=[]
            for w,b in ws.items():
                b=b.reset_index(drop=True).copy()
                c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]
                hl=(h-l)
                tr=pd.concat([h,c.shift(1)],axis=1).max(axis=1)-pd.concat([l,c.shift(1)],axis=1).min(axis=1)
                b["rm20"]=hl/hl.rolling(20).mean()
                b["rm20x"]=hl/hl.shift(1).rolling(20).mean()
                b["rm10x"]=hl/hl.shift(1).rolling(10).mean()
                b["rm60x"]=hl/hl.shift(1).rolling(60).mean()
                lr=np.log(c).diff()
                b["rng_sd90"]=(hl/c)/lr.rolling(90).std()
                b["tr20x"]=tr/tr.shift(1).rolling(20).mean()
                b["body"]=(c-o).abs()/hl.replace(0,np.nan)
                b["clv"]=(c-l)/hl.replace(0,np.nan)
                b["dayret"]=c/c.shift(1)-1
                b["fwd"]=c.shift(-H)/c-1
                b["reg"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
                g=b.iloc[::H]
                allr+=list(g["fwd"].dropna())
                g=g[g["reg"]].copy(); g["coin"]=coin; g["w"]=w
                rows.append(g)
            drift[coin]=np.mean(allr)
        df=pd.concat(rows)
        df["ex"]=df["fwd"]-df["coin"].map(drift)
        return df.dropna(subset=["ex"])
    res=[]
    for H in [3,5,10]:
        g=build(H)
        for f in ["rm20","rm20x","rm10x","rm60x","rng_sd90","tr20x","body"]:
            d=g.dropna(subset=[f])
            q=pd.qcut(d[f].rank(method="first"),3,labels=False)
            top=d.loc[q==2,"ex"]; bot=d.loc[q==0,"ex"]
            t=stats.ttest_ind(top,bot,equal_var=False).statistic
            rho=stats.spearmanr(d[f],d["ex"])
            res.append([H,f,len(d),bot.mean(),top.mean(),t,rho.correlation,rho.pvalue])
    out["variants"]=pd.DataFrame(res,columns=["H","f","n","bot","top","t","rho","p"]).round(4)
    g=build(5).dropna(subset=["rm20x","clv"])
    g["wide"]=g["rm20x"]>g["rm20x"].median()
    g["lowclose"]=g["clv"]<0.5
    out["wide_x_lowclose"]=g.groupby(["lowclose","wide"])["ex"].agg(["count","mean","std"]).round(4)
    out["by_window_wide_minus_narrow"]=g.groupby(["w","wide"])["ex"].mean().unstack().round(4)
    # book: biggest days
    dd=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            b=data["bars"][coin][w]
            d=d.copy(); d["coin"]=coin; d["w"]=w; dd.append(d)
    D=pd.concat(dd).dropna(subset=["book_return"])
    D=D[D["book_return"]!=0]
    out["book_days_in_pos"]=len(D)
    out["book_top10pct_share_of_sum"]=float(D["book_return"].nlargest(max(1,len(D)//10)).sum()/D["book_return"].sum())
    out["book_by_coin"]=D.groupby("coin")["book_return"].agg(["count","mean"]).round(5)
    return out

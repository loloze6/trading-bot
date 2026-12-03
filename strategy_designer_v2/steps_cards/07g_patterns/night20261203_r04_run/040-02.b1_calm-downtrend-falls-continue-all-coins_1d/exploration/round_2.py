def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out={}
    def tday(s,days):
        x=pd.DataFrame({"s":s,"d":days}).groupby("d")["s"].sum()
        return x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan
    hres=[];agres=[];madres=[];ddres=[]
    for H in [1,3,5,10]:
        rows=[]
        for coin,ws in data["bars"].items():
            for w,b in ws.items():
                b=b.reset_index(drop=True).copy()
                c=b["close"]
                rng=((b.high-b.low)/c).rolling(30).mean()
                b["fwd"]=c.shift(-H)/c-1
                b["dd20s"]=(c/c.rolling(20).max()-1)/rng
                b["dd60s"]=(c/c.rolling(60).max()-1)/rng
                b["ma100s"]=(c/c.rolling(100).mean()-1)/rng
                fc=b["regime_trend"].eq("falling")&b["regime_agitation"].eq("calm")
                grp=(fc!=fc.shift()).cumsum()
                b["age"]=fc.groupby(grp).cumcount()+1
                b["fc"]=fc
                b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
                b["pos"]=np.arange(len(b))
                g=b[(b.pos%H==0)&b.fwd.notna()].copy()
                g["coin"]=coin
                rows.append(g)
        d=pd.concat(rows)
        d["ex"]=d["fwd"]-d["coin"].map(d.groupby("coin")["fwd"].mean())
        f=d[d.fc].copy();f["sx"]=-f["ex"]
        hres.append({"H":H,"n":len(f),"mean_sx_pct":f.sx.mean()*100,"t":tday(f.sx,f.day)})
        if H in (3,10):
            for v,store in [("age",agres),("dd60s",ddres),("ma100s",madres)]:
                x=f[[v,"sx","day"]].dropna().copy()
                x["q"]=pd.qcut(x[v].rank(method="first"),4,labels=False)
                r={"H":H,"var":v,"rho":stats.spearmanr(x[v],x.sx)[0],"n":len(x)}
                for q in range(4):
                    s=x[x.q==q];r[f"q{q}"]=round(s.sx.mean()*100,2);r[f"t{q}"]=round(tday(s.sx,s.day),2)
                store.append(r)
    out["horizons"]=pd.DataFrame(hres).round(3)
    out["quartiles"]=pd.DataFrame(agres+ddres+madres).round(3)
    # book: daily returns in falling calm, largest gains/losses context
    rows=[]
    for coin,ws in data["days"].items():
        for w,dd in ws.items():
            b=data["bars"][coin][w].copy()
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            last=b.groupby("day").last()
            dd=dd.copy();dd["day"]=pd.to_datetime(dd["day"]).dt.floor("D")
            dd=dd.set_index("day").join(last[["regime_trend","regime_agitation","postRebalance_current_allocation"]])
            dd["fc_prev"]=(dd.regime_trend.eq("falling")&dd.regime_agitation.eq("calm")).shift()
            dd["alloc_prev"]=dd.postRebalance_current_allocation.shift()
            dd["cr_prev"]=dd.coin_return.shift()
            rows.append(dd[dd.fc_prev==True])
    k=pd.concat(rows).dropna(subset=["book_return"])
    k["absprev"]=k.cr_prev.abs()
    k["q"]=pd.qcut(k.book_return.rank(method="first"),10,labels=False)
    out["book_deciles"]=k.groupby("q").agg(n=("book_return","size"),br=("book_return","mean"),alloc=("alloc_prev","mean"),cr_prev=("cr_prev","mean"),cr=("coin_return","mean")).round(4)
    return out

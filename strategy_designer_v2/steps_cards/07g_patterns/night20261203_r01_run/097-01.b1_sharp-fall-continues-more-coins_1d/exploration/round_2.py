def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out={}
    def tt(s):
        s=s.dropna(); return s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan
    for H in [5,10]:
        rows=[]
        for coin,ws in data["bars"].items():
            allg=[]
            for w,b in ws.items():
                c=b["close"].astype(float).reset_index(drop=True)
                allg.append((c.shift(-H)/c-1).iloc[::H].dropna())
            dr=pd.concat(allg).mean(); sd=pd.concat(allg).std()
            for w,b in ws.items():
                b=b.reset_index(drop=True)
                c=b["close"].astype(float); r=c.pct_change(); v=b["volume"].astype(float)
                f=pd.DataFrame({
                  "fwd":c.shift(-H)/c-1,
                  "vratio":r.rolling(10).std()/r.rolling(60).std(),
                  "vol20":r.rolling(20).std(),
                  "r3s":(c/c.shift(3)-1)/r.rolling(20).std(),
                  "r1s":r/r.rolling(20).std(),
                  "dd20":c/c.rolling(20).max()-1,
                  "ext50":c/c.rolling(50).mean()-1,
                  "upday_lowclose":((c-b["low"])/(b["high"]-b["low"])),
                  "volr":v/v.rolling(20).mean(),
                  "ra":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated"),
                })
                f["dnvol"]=-f["r1s"].clip(upper=0)*f["volr"]
                f["coin"]=coin; f["win"]=w
                f["u"]=-(f["fwd"]-dr); f["us"]=f["u"]/sd
                rows.append(f.iloc[::H])
        d=pd.concat(rows); d=d[d["ra"]&d["fwd"].notna()]
        out[f"H{H}_n_mean_t"]=pd.Series({"n":len(d),"mean":d["u"].mean(),"t":tt(d["u"])})
        tab=[]
        for col in ["vratio","vol20","r3s","dd20","ext50","upday_lowclose","dnvol"]:
            x=d[[col,"u","win"]].dropna()
            if len(x)<20: continue
            x["b"]=pd.qcut(x[col].rank(method="first"),3,labels=False)
            sp=stats.spearmanr(x[col],x["u"])
            top=x[x.b==2]["u"]; bot=x[x.b==0]["u"]
            # sign consistency of top-tercile mean by window halves
            wins=sorted(x["win"].unique(),key=lambda s:int(s[1:]))
            half=set(wins[:len(wins)//2])
            tA=x[(x.b==2)&x.win.isin(half)]["u"].mean(); tB=x[(x.b==2)&~x.win.isin(half)]["u"].mean()
            tab.append([col,len(x),sp.correlation,sp.pvalue,bot.mean(),tt(bot),top.mean(),tt(top),tA,tB])
        out[f"H{H}_terciles"]=pd.DataFrame(tab,columns=["col","n","rho","p","bot_mean","bot_t","top_mean","top_t","top_earlywin","top_latewin"]).set_index("col")
    # trades
    tr=[]
    for coin,ws in data["trades"].items():
        for w,t in ws.items():
            if len(t): tr.append(t.assign(coin=coin))
    if tr:
        T=pd.concat(tr)
        T["d"]=T["duration_minutes"]/1440
        T["fb"]=pd.qcut(T["entry_forecast"].rank(method="first"),3,labels=False)
        out["trades_by_entryfc"]=T.groupby("fb").agg(n=("net_profit_loss_percent","size"),fc=("entry_forecast","mean"),pl=("net_profit_loss_percent","mean"),dur=("d","mean"))
        out["trades_by_coin"]=T.groupby("coin")["net_profit_loss_percent"].agg(["size","mean"])
    # book days: largest losses context
    dd=[]
    for coin,ws in data["days"].items():
        for w,x in ws.items():
            dd.append(x.assign(coin=coin,win=w))
    D=pd.concat(dd).dropna(subset=["book_return"])
    D=D[D["book_return"]!=0]
    D["q"]=pd.qcut(D["book_return"].rank(method="first"),10,labels=False)
    out["book_days_decile_coinret"]=D.groupby("q").agg(n=("book_return","size"),book=("book_return","mean"),coin=("coin_return","mean"))
    return out

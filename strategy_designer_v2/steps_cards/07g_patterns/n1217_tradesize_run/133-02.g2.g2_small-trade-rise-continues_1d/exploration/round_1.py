def explore(data):
    import pandas as pd, numpy as np
    rows=[]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"]; v=b["volume"]; tc=b["trade_count"].replace(0,np.nan)
            d=pd.DataFrame({"coin":coin,"win":w,"ts":pd.to_datetime(b["timestamp"])})
            d["ats"]=(v.rolling(3).sum()/tc.rolling(3).sum())/(v.rolling(30).sum()/tc.rolling(30).sum())-1
            d["tcr"]=tc.rolling(3).mean()/tc.rolling(30).mean()-1
            d["vr"]=v.rolling(3).mean()/v.rolling(30).mean()-1
            d["r3"]=c/c.shift(3)-1
            d["r10p"]=c/c.shift(10)-1
            lr=np.log(c).diff()
            d["vol20"]=lr.rolling(20).std()
            d["fwd"]=c.shift(-10)/c-1
            d["trend"]=b["regime_trend"]; d["agit"]=b["regime_agitation"]
            d["pos"]=np.arange(len(d))
            rows.append(d[d.pos%10==0])
    g=pd.concat(rows).dropna(subset=["fwd"])
    drift=g.groupby("coin")["fwd"].agg(["mean","std"])
    g["ex"]=g["fwd"]-g.coin.map(drift["mean"])
    g["day"]=g.ts.dt.floor("D")
    def summ(df,key):
        out=[]
        for k,s in df.groupby(key,observed=True):
            m=s.ex.mean()
            dev=(s.ex-m).groupby(s.day).sum()
            D=len(dev)
            se=np.sqrt((dev**2).sum()*D/max(D-1,1))/len(s)
            out.append(dict(group=str(k),n=len(s),days=D,mean_ex=round(m,4),t=round(m/se,2) if se>0 else np.nan))
        return pd.DataFrame(out)
    res={}
    for f in ["ats","tcr","vr","r3","r10p","vol20"]:
        g[f+"_q"]=g.groupby("coin")[f].transform(lambda x: pd.qcut(x.rank(method="first"),5,labels=False) if x.notna().sum()>=5 else np.nan)
        res[f+" quintile (per coin)"]=summ(g.dropna(subset=[f+"_q"]),f+"_q")
    g["up"]=np.sign(g.r3)
    g["cell"]=g.up.astype(str)+"|ats"+np.sign(g.ats).astype(str)+"|tc"+np.sign(g.tcr).astype(str)
    res["r3 sign x ats sign x tc sign"]=summ(g.dropna(subset=["ats","tcr","r3"]),"cell")
    g["reg"]=g.trend.astype(str)+" "+g.agit.astype(str)
    res["regime"]=summ(g,"reg")
    up=g[g.r3>0].dropna(subset=["ats_q"])
    res["rises: ats quintile"]=summ(up,"ats_q")
    dn=g[g.r3<0].dropna(subset=["ats_q"])
    res["falls: ats quintile"]=summ(dn,"ats_q")
    res["r3 quintile x regime trend"]=summ(g.dropna(subset=["r3_q"]).assign(k=lambda x:x.trend.astype(str)+" q"+x.r3_q.astype(int).astype(str)),"k")
    # book daily by regime
    dd=[]
    for coin,wins in data["days"].items():
        for w,dy in wins.items():
            b=data["bars"][coin][w]
            t=pd.to_datetime(b["timestamp"]).dt.floor("D")
            lab=pd.DataFrame({"day":t,"trend":b["regime_trend"].values,"agit":b["regime_agitation"].values,"alloc":b["postRebalance_current_allocation"].values}).groupby("day").last()
            x=dy.copy(); x["day"]=pd.to_datetime(x["day"]).dt.floor("D")
            x=x.set_index("day").join(lab)
            x["prevreg"]=(x.trend.astype(str)+" "+x.agit.astype(str)).shift(1)
            x["prevalloc"]=x.alloc.shift(1)
            x["wd"]=x.index.dayofweek
            dd.append(x.dropna(subset=["book_return"]))
    D=pd.concat(dd)
    res["book by prev regime"]=D.groupby("prevreg").agg(n=("book_return","size"),book_bps=("book_return",lambda s:s.mean()*1e4),coin_bps=("coin_return",lambda s:s.mean()*1e4),alloc=("prevalloc","mean"))
    res["coin return by weekday (bps)"]=D.groupby("wd").agg(n=("coin_return","size"),coin_bps=("coin_return",lambda s:s.mean()*1e4),t=("coin_return",lambda s:s.mean()/s.std()*np.sqrt(len(s))))
    return res

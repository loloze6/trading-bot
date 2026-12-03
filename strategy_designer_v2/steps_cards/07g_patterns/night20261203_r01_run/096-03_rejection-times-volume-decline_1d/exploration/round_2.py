def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"];h=b["high"];l=b["low"];o=b["open"];v=b["volume"]
            rng=h-l; r20=rng.rolling(20).mean().shift(1)
            ra=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            # age of rising-agitated run
            grp=(ra!=ra.shift()).cumsum()
            age=ra.groupby(grp).cumcount()+1
            newhi=h>h.shift(1).rolling(20).max()
            last_nh=pd.Series(np.where(newhi,np.arange(len(b)),np.nan)).ffill()
            since_nh=np.arange(len(b))-last_nh
            hi20=h.rolling(20).max()
            d=pd.DataFrame({"coin":coin,"win":w,"ra":ra,"idx":np.arange(len(b)),
               "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
               "stretch50":(c/c.rolling(50).mean()-1)/(r20/c),
               "stretch200":(c/c.rolling(200,min_periods=100).mean()-1),
               "age":age,"since_nh":since_nh,
               "off_hi":(hi20-c)/r20,
               "ret20":(c/c.shift(20)-1)/(r20/c),
               "vol":v/v.rolling(20).mean().shift(1),
               "dn_vol":((c<o)*(v/v.rolling(20).mean().shift(1))),
               "ret1":(c/c.shift(1)-1)/(r20/c),
               "width":rng/r20})
            for H in (3,5,10):
                d[f"f{H}"]=c.shift(-H)/c-1
                d[f"g{H}"]=(np.arange(len(b))%H==0)
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    out={}
    for H in (3,5,10):
        g=D[D[f"g{H}"]&D[f"f{H}"].notna()]
        drift=g.groupby("coin")[f"f{H}"].mean()
        D[f"a{H}"]=D[f"f{H}"]-D.coin.map(drift)
    def dayt(s,col):
        x=s.groupby("day")[col].sum(); n=len(s)
        m=s[col].mean()
        se=np.sqrt((( s.groupby("day")[col].apply(lambda z:(z-m).sum()) )**2).sum())/n
        return m/se if se>0 else np.nan
    def q(col,H=3,k=4):
        s=D[D.ra&D[f"g{H}"]&D[f"a{H}"].notna()].dropna(subset=[col]).copy()
        s["q"]=pd.qcut(s[col].rank(method="first"),k,labels=False)
        res=[]
        for qq,z in s.groupby("q"):
            res.append({"q":qq,"n":len(z),"lo":z[col].min(),"hi":z[col].max(),"m":z[f"a{H}"].mean(),"t_day":dayt(z,f"a{H}")})
        r=pd.DataFrame(res)
        rho=stats.spearmanr(s[col],s[f"a{H}"])
        r.loc[len(r)]={"q":"rho","n":len(s),"m":rho.correlation,"t_day":rho.pvalue}
        return r
    for col in ["stretch50","stretch200","age","since_nh","off_hi","ret20","dn_vol"]:
        out["q3_"+col]=q(col,3)
    for col in ["stretch50","age","ret20","width","since_nh"]:
        out["q10_"+col]=q(col,10)
    # weekday thursday check across horizons/windows
    s=D[D.ra&D.g3&D.a3.notna()].copy()
    s["wd"]=s.day.dt.weekday
    out["thu_by_coin"]=s[s.wd==3].groupby("coin").a3.agg(["count","mean"])
    out["thu_by_year"]=s[s.wd==3].groupby(s.day.dt.year).a3.agg(["count","mean"])
    # book: largest loss days, what preceded
    bd=[]
    for coin,wins in data["days"].items():
        for w,dd in wins.items():
            bd.append(dd.assign(coin=coin,win=w))
    B=pd.concat(bd)
    out["book_by_win"]=B.groupby("win").book_return.agg(["count","mean","sum"])
    tr=[]
    for coin,wins in data["trades"].items():
        for w,t in wins.items():
            if len(t): tr.append(t.assign(coin=coin,win=w))
    T=pd.concat(tr)
    out["trades"]=T.groupby("coin").net_profit_loss_percent.agg(["count","mean","median"])
    out["trades_q_entryfc"]=T.assign(q=pd.qcut(T.entry_forecast.rank(method="first"),4,labels=False)).groupby("q").agg(n=("net_profit_loss_percent","size"),fc=("entry_forecast","mean"),m=("net_profit_loss_percent","mean"))
    return out

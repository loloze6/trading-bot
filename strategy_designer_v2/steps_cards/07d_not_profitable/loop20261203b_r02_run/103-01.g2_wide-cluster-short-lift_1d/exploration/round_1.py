def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]; cases=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            b["reg"]=(b.regime_trend=="choppy")&(b.regime_agitation=="calm")
            v=b.postRebalance_total_value
            b["bk_next"]=v.shift(-1)/v-1
            b["cn_next"]=b.close.shift(-1)/b.close-1
            b["pos"]=b.postRebalance_current_allocation
            rng=(b.high-b.low)/b.close
            b["r3"]=b.close/b.close.shift(3)-1
            b["r20"]=b.close/b.close.shift(20)-1
            b["rr"]=(b.high-b.low).rolling(3).mean()/(b.high-b.low).rolling(20).mean()-1
            b["loc20"]=(b.close-b.low.rolling(20).min())/(b.high.rolling(20).max()-b.low.rolling(20).min())
            b["f3"]=b.close.shift(-3)/b.close-1
            b["day"]=pd.to_datetime(b.timestamp).dt.floor("D")
            b["coin"]=coin; b["w"]=w
            rows.append(b[b.reg][["day","coin","w","bk_next","cn_next","pos","forecast","r3","r20","rr","loc20"]])
            g=b.iloc[::3]; g=g[g.reg & g.f3.notna()]
            cases.append(g[["coin","w","forecast","f3","r3","r20","rr","loc20"]])
    R=pd.concat(rows).dropna(subset=["bk_next"])
    C=pd.concat(cases)
    # coin mean 3-day return over all windows grid
    allf={}
    for coin,ws in data["bars"].items():
        xs=[]
        for w,b in ws.items():
            c=b.close.reset_index(drop=True); xs+=list((c.shift(-3)/c-1).iloc[::3].dropna())
        allf[coin]=np.mean(xs)
    C["ex"]=C.f3-C.coin.map(allf)
    D=R.groupby("day").agg(bk=("bk_next","mean"),cn=("cn_next","mean"),pos=("pos","mean"),n=("coin","size"),fc=("forecast","mean")).sort_index()
    eq=(1+D.bk).cumprod(); dd=eq/eq.cummax()-1
    tr=dd.idxmin(); pk=eq[:tr].idxmax()
    seg=R[(R.day>pk)&(R.day<=tr)]
    out={}
    out["overall"]=pd.Series({"days":len(D),"maxdd":dd.min(),"yearly":eq.iloc[-1]**(365/len(D))-1,"dd_len_days":len(D[(D.index>pk)&(D.index<=tr)])})
    out["dd_by_coin"]=seg.groupby("coin").agg(n=("bk_next","size"),bk_sum=("bk_next","sum"),cn_sum=("cn_next","sum"),pos=("pos","mean"),fc=("forecast","mean"),r20=("r20","mean"),loc20=("loc20","mean"))
    out["dd_windows"]=seg.groupby("w").bk_next.agg(["size","sum"])
    # other big drawdowns episodes: list top 5 drawdown depths
    ddv=dd.values; eps=[];i=0
    while i<len(ddv):
        if ddv[i]<0:
            j=i
            while j<len(ddv) and ddv[j]<0: j+=1
            eps.append((ddv[i:j].min(),j-i)); i=j
        else: i+=1
    out["episodes_top"]=pd.DataFrame(sorted(eps)[:6],columns=["depth","len"])
    # book days by state
    R["inpos"]=R.pos>0
    out["by_window"]=R.groupby("w").agg(n=("bk_next","size"),bk_mean=("bk_next","mean"),cn_mean=("cn_next","mean"))
    # cases conditional
    C["fpos"]=C.forecast>0
    C["r3up"]=C.r3>0
    C["r20q"]=pd.qcut(C.r20,3,labels=["r20lo","r20mid","r20hi"])
    C["locq"]=pd.qcut(C.loc20,3,labels=["loclo","locmid","lochi"])
    def agg(g): return g.groupby(["fpos"]+([] )).ex.agg(["size","mean","std"])
    for k in ["r3up","r20q","locq"]:
        t=C.groupby([k,"fpos"],observed=True).ex.agg(["size","mean","std"])
        t["t"]=t["mean"]/(t["std"]/np.sqrt(t["size"]))
        out["cases_"+k]=t
    C["fq"]=pd.cut(C.forecast,[-1,0.001,5,10,15,21])
    t=C.groupby("fq",observed=True).ex.agg(["size","mean","std"]); t["t"]=t["mean"]/(t["std"]/np.sqrt(t["size"]))
    out["cases_fq"]=t
    # book daily return by pos and prior 1-day coin return sign while in position
    Rp=R[R.inpos].copy()
    Rp["fq"]=pd.cut(Rp.forecast,[-1,0.001,5,10,15,21])
    out["book_by_fc"]=Rp.groupby("fq",observed=True).bk_next.agg(["size","mean"])
    Rp["r20q"]=pd.qcut(Rp.r20,3,labels=["lo","mid","hi"])
    out["book_by_r20"]=Rp.groupby("r20q",observed=True).bk_next.agg(["size","mean","std"])
    return out

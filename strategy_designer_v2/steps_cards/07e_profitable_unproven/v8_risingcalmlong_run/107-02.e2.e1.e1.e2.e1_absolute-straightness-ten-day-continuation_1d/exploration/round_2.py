def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars=data["bars"]; days=data["days"]
    out={}
    # coin mean 10-bar and 5-bar returns on grid, all windows
    cases=[]
    for c in bars:
        for h in [5,10]:
            allf=[]
            for w,b in bars[c].items():
                cl=pd.Series(b["close"].values)
                fw=cl.shift(-h)/cl-1
                allf.append(fw.iloc[np.arange(0,len(cl),h)].dropna())
            mu=pd.concat(allf).mean()
            for w,b in bars[c].items():
                b=b.reset_index(drop=True)
                cl=pd.Series(b["close"].values)
                fw=cl.shift(-h)/cl-1
                dc=cl.diff().abs()
                er=(cl-cl.shift(10)).abs()/dc.rolling(10).sum()
                r10=cl/cl.shift(10)-1
                up=(cl.diff()>0).astype(float).rolling(10).mean()
                vol=cl.pct_change().rolling(60,min_periods=20).std()*np.sqrt(10)
                reg=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
                fc=b["forecast"].fillna(0)
                for i in range(0,len(b),h):
                    if reg[i] and pd.notna(fw[i]) and pd.notna(er[i]) and r10[i]>0:
                        cases.append(dict(coin=c,w=w,h=h,er=er[i],r10=r10[i],up=up[i],fc=fc[i],
                            rvol=r10[i]/vol[i] if vol[i]>0 else np.nan,exc=fw[i]-mu,fw=fw[i]))
    C=pd.DataFrame(cases)
    res=[]
    for h in [5,10]:
        s=C[C.h==h].dropna()
        for v in ["er","fc","up","rvol"]:
            sl=stats.linregress(s[v],s.exc); res.append(dict(h=h,var=v,n=len(s),t=sl.slope/sl.stderr,corr_er=np.corrcoef(s[v],s.er)[0,1]))
        s=s.copy(); s["terc"]=pd.qcut(s.er.rank(method="first"),3,labels=["low","mid","high"])
        out[f"er_terciles_h{h}"]=s.groupby("terc").agg(n=("exc","size"),mean_exc=("exc","mean"),mean_fw=("fw","mean"),
            t=("exc",lambda x:x.mean()/(x.std()/np.sqrt(len(x)))),mean_er=("er","mean"),mean_r10=("r10","mean"))
        s["ex_hi"]=s.er>s.er.median()
        out[f"er_high_by_coin_h{h}"]=s.groupby(["coin","ex_hi"]).exc.agg(["size","mean"]).unstack()
    out["univariate_r10pos"]=pd.DataFrame(res).set_index(["h","var"])
    # book daily on regime days (workflow): day regime from last bar; return next day
    rows=[]
    for c in days:
        for w,d in days[c].items():
            b=bars[c][w].copy(); b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            last=b.groupby("day").last()
            d=d.copy(); d["day"]=pd.to_datetime(d["day"])
            d=d.set_index("day").join(last[["regime_trend","regime_agitation","postRebalance_current_allocation"]])
            d["reg"]=(d.regime_trend=="rising")&(d.regime_agitation=="calm")
            d["nb"]=d.book_return.shift(-1); d["nc"]=d.coin_return.shift(-1)
            d["pos"]=d.postRebalance_current_allocation.fillna(0)
            d=d[d.reg & d.nb.notna()]
            d["coin"]=c; d["w"]=w; rows.append(d.reset_index())
    D=pd.concat(rows)
    bk=D.groupby(["w","day"]).agg(b=("nb","mean"),h=("nc","mean"),n=("coin","size"))
    out["book_regime_days"]=pd.Series({"days":len(bk),"mean_bps":bk.b.mean()*1e4,"sharpe":bk.b.mean()/bk.b.std()*np.sqrt(365),
        "hold_mean_bps":bk.h.mean()*1e4,"hold_sharpe":bk.h.mean()/bk.h.std()*np.sqrt(365),"mean_pos":D.pos.mean()})
    # leave-one-coin-out sharpe
    lo={}
    for c in D.coin.unique():
        bb=D[D.coin!=c].groupby(["w","day"]).nb.mean(); lo[c]=bb.mean()/bb.std()*np.sqrt(365)
    out["sharpe_without_coin"]=pd.Series(lo)
    # by position size tercile: is gain larger when pos larger (timing)
    D["ps"]=pd.qcut(D.pos.rank(method="first"),3,labels=["low","mid","high"])
    out["by_pos_tercile"]=D.groupby("ps").agg(n=("nc","size"),mean_pos=("pos","mean"),coin_next_bps=("nc",lambda x:x.mean()*1e4),book_next_bps=("nb",lambda x:x.mean()*1e4))
    return out

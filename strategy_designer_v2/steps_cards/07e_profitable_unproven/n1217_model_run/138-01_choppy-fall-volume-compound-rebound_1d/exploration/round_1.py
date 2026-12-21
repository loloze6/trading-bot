def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # ---- book on regime days ----
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d = b.groupby("day").last()
            d["coin_ret_next"] = d["close"].shift(-1)/d["close"]-1
            d["book_next"] = d["postRebalance_total_value"].shift(-1)/d["postRebalance_total_value"]-1
            d["pos"] = d["postRebalance_current_allocation"]
            d["coin"] = c; d["win"] = w
            d["year"] = d.index.year
            rows.append(d[["coin","win","year","regime_trend","regime_agitation","coin_ret_next","book_next","pos","close","volume"]])
    D = pd.concat(rows).reset_index()
    cm = D.groupby("coin")["coin_ret_next"].mean()
    D["drift"] = D["coin"].map(cm)
    R = D[(D.regime_trend=="choppy")].dropna(subset=["book_next","coin_ret_next"])
    R = R.assign(mkt=R.pos*R.drift, timing=R.book_next-R.pos*R.drift)
    out["book_choppy_days"] = pd.Series({"coin_days":len(R),"mean_bps":R.book_next.mean()*1e4,
        "mkt_part_bps":R.mkt.mean()*1e4,"timing_bps":R.timing.mean()*1e4,
        "t_mean":stats.ttest_1samp(R.book_next,0).statistic,"hold_bps":R.coin_ret_next.mean()*1e4})
    g = lambda k: R.groupby(k).agg(n=("book_next","size"),sum_pct=("book_next",lambda x:x.sum()*100),
        mean_bps=("book_next",lambda x:x.mean()*1e4),timing_bps=("timing",lambda x:x.mean()*1e4),
        hold_bps=("coin_ret_next",lambda x:x.mean()*1e4))
    out["by_coin"] = g("coin"); out["by_window"] = g("win"); out["by_agitation"] = g("regime_agitation")
    # top-days concentration
    s = R.book_next.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total_pct":s.sum()*100,"top20_pct":s.head(20).sum()*100,"top50_pct":s.head(50).sum()*100})
    # ---- cases on grid, choppy, down day ----
    cases = []
    for c, ws in bars.items():
        allret = {}
        for h in [1,2,3,5]:
            v=[]
            for w,b in ws.items():
                cl=b["close"].values; v+=list(cl[h::h][:len(cl[0::h])]/cl[0::h][:len(cl[h::h])]-1)
            allret[h]=np.nanmean(v)
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            r=b.close.pct_change(); sd=r.rolling(20).std(); vr=b.volume/b.volume.rolling(20).mean()
            for h in [1,2,3,5]:
                fwd=b.close.shift(-h)/b.close-1
                idx=np.arange(0,len(b),2)
                df=pd.DataFrame({"fall":-r/sd,"vr":vr,"ex":fwd-allret[h],"ret1":r,"tr":b.regime_trend,"ag":b.regime_agitation,"day":b.timestamp}).iloc[idx]
                df["h"]=h; df["coin"]=c; df["win"]=w
                cases.append(df)
    C=pd.concat(cases); C=C[(C.tr=="choppy")&(C.ret1<0)].dropna()
    def reg(df,cols):
        X=np.column_stack([np.ones(len(df))]+[df[k].values for k in cols]); y=df.ex.values
        bta,*_=np.linalg.lstsq(X,y,rcond=None); e=y-X@bta
        days=pd.factorize(df.day)[0]; XtX=np.linalg.inv(X.T@X)
        S=np.zeros((X.shape[1],X.shape[1]))
        for dd in np.unique(days):
            m=days==dd; u=X[m].T@e[m]; S+=np.outer(u,u)
        V=XtX@S@XtX; return {f"b_{k}":bta[i+1] for i,k in enumerate(cols)} | {f"t_{k}":bta[i+1]/np.sqrt(V[i+1,i+1]) for i,k in enumerate(cols)}
    res={}
    for h in [1,2,3,5]:
        d=C[C.h==h].copy(); d["prod"]=d.fall*d.vr; d["lvr"]=np.log(d.vr)
        res[f"h{h}_fall"]=reg(d,["fall"]); res[f"h{h}_vr"]=reg(d,["lvr"]); res[f"h{h}_add"]=reg(d,["fall","lvr"])
        res[f"h{h}_n"]={"n":len(d),"mean_ex_pct":d.ex.mean()*100}
    out["regressions"]=pd.DataFrame(res).T.round(4)
    d=C[C.h==2].copy()
    d["fq"]=pd.qcut(d.fall,3,labels=["smallF","midF","bigF"]); d["vq"]=pd.qcut(d.vr,3,labels=["lowV","midV","highV"])
    out["grid_h2_mean_ex_pct"]=d.pivot_table(index="fq",columns="vq",values="ex",aggfunc="mean")*100
    out["grid_h2_n"]=d.pivot_table(index="fq",columns="vq",values="ex",aggfunc="size")
    out["h2_by_agitation"]=d.groupby("ag").ex.agg(["size","mean"])
    # up days in choppy too, for comparison
    return out

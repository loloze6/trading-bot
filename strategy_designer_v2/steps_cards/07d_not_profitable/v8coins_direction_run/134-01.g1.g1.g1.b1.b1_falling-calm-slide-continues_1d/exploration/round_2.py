def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    # 1. book chain on regime days: per day mean over coins in regime (regime at previous close)
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            reg = (b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")
            ts = pd.to_datetime(b["timestamp"]).dt.floor("D")
            bd = pd.Series(reg.values, index=ts).groupby(level=0).last()
            al = pd.Series(b["postRebalance_current_allocation"].fillna(0).values, index=ts).groupby(level=0).last()
            dd = d.copy(); dd["day"]=pd.to_datetime(dd["day"]).dt.floor("D")
            dd["regprev"] = dd["day"].map(bd).shift(1)
            dd["allocprev"] = dd["day"].map(al).shift(1)
            dd["coin"]=coin; dd["window"]=w
            D.append(dd)
    D = pd.concat(D)
    Dr = D[D["regprev"]==True].dropna(subset=["book_return"])
    wo = {f"w{i}":i for i in range(1,40)}
    Dr["wn"] = Dr["window"].map(wo)
    daily = Dr.groupby(["wn","day"])["book_return"].mean().sort_index()
    v = (1+daily).cumprod(); peak = v.cummax(); dd_ = v/peak-1
    out["n_book_days"] = len(daily)
    out["max_dd"] = float(dd_.min())
    out["total_chain"] = float(v.iloc[-1]-1)
    trough = dd_.idxmin()
    pk = v.loc[:trough].idxmax()
    out["dd_peak_trough_window"] = f"peak w{pk[0]}, trough w{trough[0]}, days between {list(daily.index).index(trough)-list(daily.index).index(pk)}"
    # five worst book days with coin positions
    worst = daily.nsmallest(8)
    rows=[]
    for (wn,day),r in worst.items():
        sub = Dr[(Dr["wn"]==wn)&(Dr["day"]==day)]
        held = sub[sub["allocprev"]!=0]
        for _,h in held.iterrows():
            rows.append(dict(wn=wn, book_day=r, coin=h["coin"], alloc=h["allocprev"], coin_ret=h["coin_return"], ncoins=len(sub)))
    out["worst_days"] = pd.DataFrame(rows)
    # drawdown by window: deepest within each window
    ddw = {}
    for wn, s in daily.groupby(level=0):
        vv=(1+s).cumprod(); ddw[f"w{wn}"]=float((vv/vv.cummax()-1).min())
    out["dd_by_window"] = pd.Series(ddw)
    # 2. broad signal study on all bars in falling calm, 10-day grid per window
    recs=[]
    for coin, wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True); c=b["close"].values; n=len(b)
            r=pd.Series(c).pct_change(); sd=r.rolling(20).std()
            reg=((b["regime_trend"]=="falling")&(b["regime_agitation"]=="calm")).values
            for i in range(22, n-10):
                if not reg[i]: continue
                fall=r.iloc[i-2]/sd.iloc[i-2]
                slide=(c[i]/c[i-2]-1)/(sd.iloc[i]*np.sqrt(2))
                after=(c[i]/c[i-2]-1)  # move since fall day close
                recs.append(dict(coin=coin,wn=wo[w],i=i,grid=i//10,fall=fall,slide=slide,
                                 lastday=r.iloc[i]/sd.iloc[i], fwd=-(c[i+10]/c[i]-1),
                                 ret20=c[i]/c[i-20]-1, sdv=sd.iloc[i]))
    R=pd.DataFrame(recs)
    # drift: mean of non-overlapping 10-bar returns over all coin windows (all bars)
    dr=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            c=b["close"].values
            for k in range(0,len(c)-10,10): dr.append((coin,c[k+10]/c[k]-1))
    drift=pd.DataFrame(dr,columns=["coin","r"]).groupby("coin")["r"].mean()
    R["un"]=R["fwd"]+R["coin"].map(drift)
    def summ(x):
        x=x.drop_duplicates(["coin","wn","grid"])
        if len(x)<2: return pd.Series(dict(n=len(x),mean=x["un"].mean() if len(x) else np.nan,t=np.nan))
        return pd.Series(dict(n=len(x),mean=x["un"].mean(),t=x["un"].mean()/(x["un"].std()/np.sqrt(len(x)))))
    sharp=R["fall"]<=-2; sl=R["slide"]<0
    groups={"sharp&slide":R[sharp&sl],"sharp&bounce":R[sharp&~sl],"nosharp&slide":R[~sharp&(R["slide"]<-0.75)],
            "all_regime":R}
    out["groups"]=pd.DataFrame({k:summ(g) for k,g in groups.items()}).T
    S=R[sharp&sl].drop_duplicates(["coin","wn","grid"])
    for col in ["fall","slide","lastday","ret20","sdv"]:
        if len(S)>=6:
            q=pd.qcut(S[col].rank(method="first"),3,labels=["lo","mid","hi"])
            out["sig_by_"+col]=S.groupby(q)["un"].agg(["count","mean","median","min"])
    # control: fall depth without slide condition among sharp falls
    S2=R[sharp].drop_duplicates(["coin","wn","grid"])
    q=pd.qcut(S2["fall"].rank(method="first"),3,labels=["lo","mid","hi"])
    out["allsharp_by_fall"]=S2.groupby(q)["un"].agg(["count","mean"])
    # control: steep ret20 without sharp fall
    N=R[~sharp].drop_duplicates(["coin","wn","grid"])
    q=pd.qcut(N["ret20"].rank(method="first"),3,labels=["lo","mid","hi"])
    out["nosharp_by_ret20"]=N.groupby(q)["un"].agg(["count","mean"])
    return out

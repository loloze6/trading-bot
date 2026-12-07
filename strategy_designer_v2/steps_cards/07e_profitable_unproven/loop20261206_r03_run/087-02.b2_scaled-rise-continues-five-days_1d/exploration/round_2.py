def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            c=b["close"].values
            ts=pd.to_datetime(b["timestamp"])
            d=pd.DataFrame({"coin":coin,"w":w,"year":ts.dt.year,"dkey":ts.dt.floor("D").astype("int64"),
                "inreg":((b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")).values,
                "pos":b["postRebalance_current_allocation"].fillna(0).values})
            d["r1"]=np.r_[c[1:]/c[:-1]-1,np.nan]
            for h in [3,5,10]:
                d[f"f{h}"]=np.r_[c[h:]/c[:-h]-1,[np.nan]*h] if len(c)>h else np.nan
            s=pd.Series(c); sd=s.pct_change().rolling(30).std()
            d["push"]=(s.pct_change(3)/sd).values
            d["r20s"]=(s.pct_change(20)/(sd*np.sqrt(20))).values
            d["pos_in_w"]=np.arange(len(d))
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    cm=D.groupby("coin")["r1"].mean(); D["cm"]=D.coin.map(cm)
    R=D[D.inreg & D.r1.notna()].copy()
    R["gain"]=R.pos*R.r1; R["mkt"]=R.pos*R.cm; R["timing"]=R.gain-R.mkt
    out={}
    out["timing_by_window"]=R.groupby("w").agg(days=("gain","size"),gain=("gain","sum"),mkt=("mkt","sum"),timing=("timing","sum"))
    big=R.w.isin(["w5","w16"])
    out["timing_ex_w5w16"]=pd.Series({"gain":R[~big].gain.sum(),"mkt":R[~big].mkt.sum(),"timing":R[~big].timing.sum(),"days":(~big).sum()})
    # timing by push quintile on the day (position decided by recent push)
    R["pq"]=pd.qcut(R.push,5,labels=False,duplicates="drop")
    out["timing_by_push_q"]=R.groupby("pq").agg(days=("gain","size"),push=("push","mean"),inpos=("pos",lambda x:(x>0).mean()),
        timing=("timing","sum"),r1_ex_bps=("r1",lambda x:np.nan),gain=("gain","sum"))
    R["ex1"]=R.r1-R.cm
    out["next1_ex_by_push_q"]=R.groupby("pq").ex1.agg(lambda x:x.mean()*1e4)
    res=[]
    for h in [3,5,10]:
        G=D[D.pos_in_w%h==0]
        mh=G.groupby("coin")[f"f{h}"].mean()
        G=G[G.inreg & G[f"f{h}"].notna() & G.push.notna()].copy()
        G["ex"]=G[f"f{h}"]-G.coin.map(mh)
        thr=G.push.quantile(0.75)
        for lab,gg in [("top_all",G[G.push>=thr]),("top_ex_w5w16",G[(G.push>=thr)&~G.w.isin(["w5","w16"])]),
                       ("top_w5w16",G[(G.push>=thr)&G.w.isin(["w5","w16"])]),("rest_ex",G[(G.push<thr)&~G.w.isin(["w5","w16"])])]:
            if len(gg)<3: continue
            dd=gg.groupby("dkey").ex.sum(); n=len(gg); m=gg.ex.mean()
            se=np.sqrt((dd-dd.size/ n*0).pow(0).sum()) if False else None
            dev=(gg.ex-m).groupby(gg.dkey).sum(); se=np.sqrt((dev**2).sum())/n
            res.append({"h":h,"set":lab,"n":n,"days":dd.size,"ex%":m*100,"t_day":m/se if se>0 else np.nan})
        # top vs push>0 and r20s high
        gg=G[(G.push>=thr)]; 
        res.append({"h":h,"set":"top_r20s_hi","n":(gg.r20s>gg.r20s.median()).sum(),"days":np.nan,
                    "ex%":gg[gg.r20s>gg.r20s.median()].ex.mean()*100,"t_day":np.nan})
        res.append({"h":h,"set":"top_r20s_lo","n":(gg.r20s<=gg.r20s.median()).sum(),"days":np.nan,
                    "ex%":gg[gg.r20s<=gg.r20s.median()].ex.mean()*100,"t_day":np.nan})
        res.append({"h":h,"set":"push_thr","n":np.nan,"days":np.nan,"ex%":thr,"t_day":np.nan})
    out["top_push"]=pd.DataFrame(res)
    return out

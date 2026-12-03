def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=5
    rows=[]; drift={}
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].values
            for i in range(0,len(c)-H,H):
                allr.append(c[i+H]/c[i]-1)
        drift[coin]=np.mean(allr) if allr else 0
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            n=len(b)
            c=b["close"]; h=b["high"]; l=b["low"]; o=b["open"]; v=b["volume"]
            r1=c.pct_change()
            f=pd.DataFrame({
             "ret1":r1,"ret5":c/c.shift(5)-1,"ret10":c/c.shift(10)-1,"ret20":c/c.shift(20)-1,
             "dist_hi20":c/h.rolling(20).max()-1,"dist_lo20":c/l.rolling(20).min()-1,
             "clv":(c-l)/(h-l).replace(0,np.nan),
             "range_rel":((h-l)/c)/((h-l)/c).rolling(20).mean(),
             "vol5_20":r1.rolling(5).std()/r1.rolling(20).std(),
             "volu_spike":v/v.rolling(20).mean(),
             "vratio30":np.log(v.rolling(30).mean()/v.shift(30).rolling(30).mean()),
             "upmax20":r1.rolling(20).max(),
             "body":(c-o)/(h-l).replace(0,np.nan),
             "ret5_over_vol":(c/c.shift(5)-1)/(r1.rolling(20).std()*np.sqrt(5)),
            })
            f["fwd"]=c.shift(-H)/c-1
            f["coin"]=coin; f["win"]=w
            f["day"]=b["timestamp"].astype(str).str[:10].values
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday.values
            f["ra"]=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")).values
            f["pos"]=np.arange(n)
            f["alloc"]=b["postRebalance_current_allocation"].values
            rows.append(f)
    d=pd.concat(rows,ignore_index=True)
    d["ex"]=d["fwd"]-d["coin"].map(drift)
    g=d[(d.pos%H==0)&d.ra&d.fwd.notna()]
    out={"n_grid_ra":len(g),"days_ra":g.day.nunique(),"mean_ex_ra":g.ex.mean(),"mean_fwd_ra":g.fwd.mean()}
    feats=["ret1","ret5","ret10","ret20","ret5_over_vol","dist_hi20","dist_lo20","clv","range_rel","vol5_20","volu_spike","vratio30","upmax20","body"]
    res=[]
    for ft in feats:
        x=g[[ft,"ex","day"]].dropna().copy()
        x["q"]=pd.qcut(x[ft].rank(method="first"),5,labels=False)
        qm=x.groupby("q")["ex"].mean()
        x["s"]=(x[ft].rank(pct=True)-0.5)*x["ex"]
        ds=x.groupby("day")["s"].sum()
        t=ds.mean()/(ds.std()/np.sqrt(len(ds)))
        # top quintile vs rest welch t, day-summed not; simple
        top=x[x.q==4]["ex"]; rest=x[x.q<4]["ex"]
        res.append([ft,len(x),len(ds),stats.spearmanr(x[ft],x["ex"])[0],t,stats.ttest_ind(top,rest,equal_var=False)[0]]+list(qm.values))
    out["features"]=pd.DataFrame(res,columns=["feat","n","days","rho","t_day","t_q5_vs_rest","q1","q2","q3","q4","q5"]).round(4)
    out["by_weekday_ra"]=g.groupby("wd")["ex"].agg(["count","mean"]).round(4)
    out["by_coin_ra"]=g.groupby("coin")["ex"].agg(["count","mean"]).round(4)
    out["by_window_ra"]=g.groupby("win")["ex"].agg(["count","mean"]).round(4)
    # book: short vs long days in regime
    ra=d[d.ra & d.alloc.notna()].copy()
    ra["nxt"]=ra.groupby(["coin","win"])["ret1"].shift(-1)
    ra["side"]=np.sign(ra.alloc)
    ra["gain"]=ra.alloc*ra.nxt
    out["book_by_side"]=ra.groupby("side")["gain"].agg(["count","mean","std"]).round(5)
    # time since regime start
    return out

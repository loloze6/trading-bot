def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    H=[3,5,10]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float); hi=b["high"].astype(float); lo=b["low"].astype(float); o=b["open"].astype(float)
            r=c.pct_change()
            f=pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(len(b))})
            f["ra"]=(b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            v20=r.rolling(20).std()
            f["z3"]=(c/c.shift(3)-1)/(v20*np.sqrt(3))
            f["z1"]=r/v20
            f["z10"]=(c/c.shift(10)-1)/(v20*np.sqrt(10))
            f["swing"]=r.rolling(5).std()/v20-1
            f["dhigh20"]=(c/c.rolling(20).max()-1)/v20
            f["clpos"]=(c-lo)/(hi-lo).replace(0,np.nan)
            f["range_z"]=((hi-lo)/c)/v20
            f["volz"]=np.log(b["volume"].astype(float)/b["volume"].astype(float).rolling(20).mean())
            f["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            f["alloc"]=b["postRebalance_current_allocation"].astype(float)
            for h in H:
                f[f"f{h}"]=c.shift(-h)/c-1
            rows.append(f)
    A=pd.concat(rows,ignore_index=True)
    out={}
    for h in H:
        g=A[A.pos%h==0]
        drift=g.groupby("coin")[f"f{h}"].mean()
        A[f"u{h}"]=-(A[f"f{h}"]-A.coin.map(drift))  # short-side unusual
    out["drift10_by_coin"]=A[A.pos%10==0].groupby("coin")["f10"].agg(["mean","std","count"])
    RA=A[A.ra]
    out["ra_share_by_coin"]=A.groupby("coin")["ra"].mean()
    res=[]
    for h in [5,10]:
        g=RA[RA.pos%h==0]
        for feat in ["z3","z1","z10","swing","dhigh20","clpos","range_z","volz"]:
            d=g[[feat,f"u{h}"]].dropna()
            if len(d)<20: continue
            rho,p=stats.spearmanr(d[feat],d[f"u{h}"])
            q=pd.qcut(d[feat],3,labels=False,duplicates="drop")
            m=d.groupby(q)[f"u{h}"].mean()
            res.append({"h":h,"feat":feat,"n":len(d),"rho":rho,"p":p,"lowT":m.iloc[0],"midT":m.iloc[1] if len(m)>2 else np.nan,"highT":m.iloc[-1]})
    out["ra_grid_feature_vs_short_unusual"]=pd.DataFrame(res).round(4)
    g=RA[RA.pos%10==0].dropna(subset=["u10"])
    out["ra_u10_overall"]=pd.Series({"mean":g.u10.mean(),"t":g.u10.mean()/(g.u10.std()/np.sqrt(len(g))),"n":len(g)})
    out["ra_u10_by_window"]=g.groupby("win")["u10"].agg(["mean","count"]).round(4)
    g5=RA[RA.pos%5==0].dropna(subset=["u5"])
    out["ra_u5_by_wd"]=g5.groupby("wd")["u5"].agg(["mean","count"]).round(4)
    # book: daily returns in regime
    dd=[]
    for coin,wins in data["days"].items():
        for w,d in wins.items():
            b=data["bars"][coin][w]
            x=d.copy(); x["coin"]=coin; x["win"]=w
            x["ra"]=((b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")).values[:len(x)] if len(b)==len(x) else np.nan
            x["alloc"]=b["postRebalance_current_allocation"].astype(float).shift(1).values[:len(x)] if len(b)==len(x) else np.nan
            dd.append(x)
    D=pd.concat(dd,ignore_index=True)
    Dr=D[D.ra==True]
    out["book_ra_by_win"]=Dr.groupby("win").agg(book=("book_return","mean"),coin=("coin_return","mean"),n=("coin","count")).round(5)
    inpos=Dr[Dr.alloc.abs()>1e-6]
    out["inpos_coinret"]=pd.Series({"mean_coin_ret_inpos":inpos.coin_return.mean(),"n":len(inpos),"mean_coin_ret_ra":Dr.coin_return.mean(),"n_ra":len(Dr)})
    tr=[]
    for coin,wins in data["trades"].items():
        for w,t in wins.items():
            if len(t): tt=t.copy(); tt["coin"]=coin; tr.append(tt)
    T=pd.concat(tr) if tr else pd.DataFrame()
    if len(T):
        T["days"]=T.duration_minutes/1440
        out["trades"]=T.groupby("coin").agg(n=("side","count"),pl=("profit_loss_percent","mean"),win=("profit_loss_percent",lambda s:(s>0).mean()),dur=("days","mean")).round(3)
    return out

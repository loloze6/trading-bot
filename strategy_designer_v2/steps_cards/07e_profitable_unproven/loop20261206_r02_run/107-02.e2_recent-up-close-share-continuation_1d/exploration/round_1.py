def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars=data["bars"]
    rows=[]
    for c in bars:
        for w,df in bars[c].items():
            d=df.copy().reset_index(drop=True)
            d["ret1"]=d["close"].shift(-1)/d["close"]-1
            d["pos"]=d["postRebalance_current_allocation"].fillna(0)
            d["inreg"]=(d["regime_trend"]=="rising")&(d["regime_agitation"]=="calm")
            up=(d["close"]>d["close"].shift(1)).astype(float)
            up[d["close"].shift(1).isna()]=np.nan
            d["upshare"]=up.rolling(10).mean()
            d["past10"]=d["close"]/d["close"].shift(10)-1
            d["past20"]=d["close"]/d["close"].shift(20)-1
            for h in [1,3,5,10,20]:
                d[f"f{h}"]=d["close"].shift(-h)/d["close"]-1
            d["coin"]=c; d["win"]=w; d["i"]=np.arange(len(d))
            d["year"]=pd.to_datetime(d["timestamp"]).dt.year
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    out={}
    # coin drift per day over all windows
    drift=A.groupby("coin")["ret1"].mean()
    A["drift"]=A["coin"].map(drift)
    R=A[A["inreg"]&A["ret1"].notna()].copy()
    R["g"]=R["pos"]*R["ret1"]; R["m"]=R["pos"]*R["drift"]
    R["day"]=pd.to_datetime(R["timestamp"]).dt.floor("D")
    D=R.groupby("day").agg(g=("g","mean"),m=("m","mean"),h=("ret1","mean"),pos=("pos","mean"),n=("g","size"),year=("year","first"))
    out["book"]=pd.Series({"days":len(D),"mean_bps":D.g.mean()*1e4,"market_part_bps":D.m.mean()*1e4,"timing_bps":(D.g-D.m).mean()*1e4,
        "hold_mean_bps":D.h.mean()*1e4,"mean_pos":D.pos.mean(),"sharpe":D.g.mean()/D.g.std()*np.sqrt(365),"hold_sharpe":D.h.mean()/D.h.std()*np.sqrt(365),
        "t_timing":stats.ttest_1samp(D.g-D.m,0).statistic})
    bc=R.groupby("coin").agg(n=("g","size"),gain_sum=("g","sum"),pos=("pos","mean"),hold=("ret1","mean"),timing=("g",lambda s: 0))
    bc["timing"]=R.groupby("coin").apply(lambda x:(x.g-x.m).sum())
    out["by_coin"]=bc
    by=R.groupby("year").agg(n=("g","size"),gain_sum=("g","sum"),pos=("pos","mean"),hold=("ret1","mean"))
    by["timing"]=R.groupby("year").apply(lambda x:(x.g-x.m).sum()); out["by_year"]=by
    bw=R.groupby("win").agg(n=("g","size"),gain_sum=("g","sum"),hold=("ret1","mean")); out["by_window"]=bw
    # concentration: top days
    s=D.g.sort_values(ascending=False)
    out["concentration"]=pd.Series({"total":D.g.sum(),"top10":s.head(10).sum(),"top20":s.head(20).sum(),"pos_share_corr_pos_ret": np.corrcoef(R.pos,R.ret1)[0,1]})
    # grid regressions at horizons
    res=[]
    for h in [1,3,5,10,20]:
        G=A[(A["i"]%h==0)&A["inreg"]].dropna(subset=[f"f{h}","upshare","past10"]).copy()
        hd=A[A["i"]%h==0].groupby("coin")[f"f{h}"].mean()
        G["y"]=G[f"f{h}"]-G["coin"].map(hd)
        sl=stats.linregress(G.upshare,G.y)
        X=np.column_stack([np.ones(len(G)),G.upshare,G.past10]); b,_,_,_=np.linalg.lstsq(X,G.y,rcond=None)
        sl2=stats.linregress(G.past10,G.y)
        res.append({"h":h,"n":len(G),"slope_up":sl.slope,"t_up":sl.slope/sl.stderr,"b_up_ctrl":b[1],"b_past10_ctrl":b[2],"t_past10":sl2.slope/sl2.stderr,"mean_y":G.y.mean(),"t_y":stats.ttest_1samp(G.y,0).statistic,"mean_raw":G[f"f{h}"].mean()})
    out["horizons"]=pd.DataFrame(res)
    # quintile of upshare / past10 / vol at h=10
    G=A[(A["i"]%10==0)&A["inreg"]].dropna(subset=["f10","upshare","past20"]).copy()
    hd=A[A["i"]%10==0].groupby("coin")["f10"].mean(); G["y"]=G.f10-G.coin.map(hd)
    G["upq"]=G.upshare.round(1)
    out["by_upshare"]=G.groupby("upq")["y"].agg(["count","mean"])
    G["p20q"]=pd.qcut(G.past20,4,labels=False)
    out["by_past20q"]=G.groupby("p20q")["y"].agg(["count","mean","std"])
    # realised vol quartile
    G["vq"]=pd.qcut(G["sizing_realised_vol"],4,labels=False,duplicates="drop")
    out["by_volq"]=G.groupby("vq").agg(n=("y","size"),y=("y","mean"),pos=("pos","mean"))
    return out

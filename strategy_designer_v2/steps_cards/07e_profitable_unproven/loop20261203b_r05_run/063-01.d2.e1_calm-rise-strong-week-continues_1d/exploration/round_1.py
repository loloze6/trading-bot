def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,wins in data["bars"].items():
        allc=[]
        for w,b in wins.items():
            allc.append(b["close"].pct_change().dropna())
        mu=pd.concat(allc).mean()
        for w,b in wins.items():
            b=b.reset_index(drop=True)
            r1=b["close"].shift(-1)/b["close"]-1
            df=pd.DataFrame({"coin":coin,"w":w,"pos":b["postRebalance_current_allocation"],
                "fc":b["forecast"],"r1":r1,"mu":mu,
                "reg":(b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                "year":pd.to_datetime(b["timestamp"]).dt.year,"i":np.arange(len(b))})
            for h in (1,3,5,10,20):
                df[f"f{h}"]=b["close"].shift(-h)/b["close"]-1
            # scaled 5d move recomputed
            dr=b["close"].pct_change()
            df["s5"]=(b["close"]/b["close"].shift(5)-1)/(dr.rolling(30).std()*np.sqrt(5))
            df["s1"]=dr/dr.rolling(30).std()
            rows.append(df)
    d=pd.concat(rows).dropna(subset=["r1"])
    d["gain"]=d["pos"]*d["r1"]; d["mkt"]=d["pos"]*d["mu"]
    r=d[d.reg]
    out={}
    out["overall"]=pd.Series({"coin_days":len(r),"mean_gain_bps":r.gain.mean()*1e4,"mkt_part_bps":r.mkt.mean()*1e4,
        "share_long":(r.pos>0).mean(),"share_short":(r.pos<0).mean(),"mean_pos":r.pos.mean(),
        "hold_mean_bps":r.r1.mean()*1e4,"t_gain":stats.ttest_1samp(r.gain,0).statistic})
    r=r.assign(side=np.sign(r.pos))
    out["by_side"]=r.groupby("side").agg(n=("gain","size"),gain_bps=("gain",lambda x:x.mean()*1e4),
        sumgain=("gain","sum"),r1_bps=("r1",lambda x:x.mean()*1e4),abspos=("pos",lambda x:x.abs().mean()))
    out["by_coin"]=r.groupby(["coin","side"]).agg(n=("gain","size"),sumgain=("gain","sum"),r1_bps=("r1",lambda x:x.mean()*1e4))
    out["by_window"]=r.groupby("w").agg(n=("gain","size"),sumgain=("gain","sum"),longshare=("side",lambda x:(x>0).mean()),r1_bps=("r1",lambda x:x.mean()*1e4))
    out["by_year"]=r.groupby("year").agg(n=("gain","size"),sumgain=("gain","sum"),r1_bps=("r1",lambda x:x.mean()*1e4))
    # graded: forecast quintiles vs forward returns (overlapping, exploratory) in regime
    q=r.dropna(subset=["f10"]).copy()
    q["fq"]=pd.qcut(q.fc.rank(method="first"),5,labels=False)
    out["fc_quint_fwd_bps"]=q.groupby("fq")[["fc","f1","f3","f5","f10","f20"]].mean().mul([1,1e4,1e4,1e4,1e4,1e4])
    q["sq"]=pd.qcut(q.s5.rank(method="first"),5,labels=False)
    out["s5_quint_fwd_bps"]=q.groupby("sq")[["s5","f1","f3","f5","f10","f20"]].mean().mul([1,1e4,1e4,1e4,1e4,1e4])
    q["s1q"]=pd.qcut(q.s1.rank(method="first"),5,labels=False)
    out["s1_quint_fwd_bps"]=q.groupby("s1q")[["s1","f1","f3","f5","f10","f20"]].mean().mul([1,1e4,1e4,1e4,1e4,1e4])
    # daily book from days table on regime days
    bk=[]
    for coin,wins in data["days"].items():
        for w,dd in wins.items():
            bk.append(dd.assign(coin=coin,w=w))
    bk=pd.concat(bk)
    out["days_book"]=pd.Series({"mean_book_ret_bps_all":bk.book_return.mean()*1e4,"n":bk.book_return.notna().sum()})
    return out

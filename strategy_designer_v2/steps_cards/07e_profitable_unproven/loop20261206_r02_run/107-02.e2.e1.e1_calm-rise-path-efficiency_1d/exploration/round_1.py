def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; trades = data["trades"]
    rows = []
    for c, ws in bars.items():
        allret = []
        for w, b in ws.items():
            r = b["close"].pct_change().shift(-1)
            allret.append(r.dropna())
        mu = pd.concat(allret).mean() if allret else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            nxt = b["close"].shift(-1)/b["close"]-1
            a = b["postRebalance_current_allocation"].fillna(0)
            inreg = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            cl = b["close"]
            df = pd.DataFrame({"coin":c,"win":w,"ts":pd.to_datetime(b["timestamp"]),"alloc":a,"nxt":nxt,"inreg":inreg,
                "gain":a*nxt,"mkt":a*mu,"fc":b["forecast"],
                "past10":cl/cl.shift(10)-1,"past20":cl/cl.shift(20)-1,
                "up10":(cl.diff()>0).astype(float).rolling(10).mean(),
                "eff10":(cl-cl.shift(10))/cl.diff().abs().rolling(10).sum(),
                "dhigh20":cl/cl.rolling(20).max()-1,
                "vol20":cl.pct_change().rolling(20).std(),
                "f1":nxt,"f3":cl.shift(-3)/cl-1,"f5":cl.shift(-5)/cl-1,"f10":cl.shift(-10)/cl-1,"f20":cl.shift(-20)/cl-1,
                "pos":np.arange(len(b)),"mu":mu})
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.inreg & D.nxt.notna()].copy()
    R["year"]=R.ts.dt.year
    day = R.groupby("ts").agg(gain=("gain","mean"),mkt=("mkt","mean"),hold=("nxt","mean"))
    out["book overall"] = pd.Series({"days":len(day),"mean_bps":day.gain.mean()*1e4,"mkt_part_bps":day.mkt.mean()*1e4,
        "timing_bps":(day.gain-day.mkt).mean()*1e4,"hold_bps":day.hold.mean()*1e4,
        "t_gain":stats.ttest_1samp(day.gain,0).statistic,"t_timing":stats.ttest_1samp(day.gain-day.mkt,0).statistic,
        "share_in_pos":(R.alloc.abs()>1e-6).mean(),"mean_alloc":R.alloc.mean()})
    out["by coin"] = R.groupby("coin").agg(n=("gain","size"),sum_gain=("gain","sum"),sum_mkt=("mkt","sum"),hold_mean_bps=("nxt",lambda x:x.mean()*1e4),alloc=("alloc","mean"))
    out["by window"] = R.groupby("win").agg(n=("gain","size"),sum_gain=("gain","sum"),sum_mkt=("mkt","sum"),hold_sum=("nxt","sum"))
    out["by year"] = R.groupby("year").agg(n=("gain","size"),sum_gain=("gain","sum"),sum_mkt=("mkt","sum"))
    # gain in vs out of position, by veto (past10>0)
    R["pos_on"]=R.alloc.abs()>1e-6
    out["in/out pos"] = R.groupby(["pos_on"]).agg(n=("nxt","size"),nxt_bps=("nxt",lambda x:x.mean()*1e4),past10=("past10","mean"),eff=("eff10","mean"))
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c,ws in trades.items() for w,t in ws.items() if len(t)], ignore_index=True)
    if len(T):
        p = T.net_profit_loss_percent.sort_values(ascending=False)
        out["trades"] = pd.Series({"n":len(T),"sum":p.sum(),"top5":p.head(5).sum(),"top10":p.head(10).sum(),"win_rate":(p>0).mean(),"median":p.median()})
    # grid predictive tests in regime, horizon h
    res=[]
    for h in [1,3,5,10,20]:
        G = D[D.inreg & (D.pos % h ==0)].copy()
        G["y"]=G["f%d"%h]-G.mu*h
        for v in ["eff10","up10","past10","past20","dhigh20","vol20","fc"]:
            g=G[[v,"y"]].dropna()
            if len(g)>20:
                rr=stats.spearmanr(g[v],g.y)
                sl=stats.linregress(g[v],g.y)
                q=pd.qcut(g[v].rank(method="first"),3,labels=False)
                res.append({"h":h,"var":v,"n":len(g),"rho":rr.correlation,"slope_t":sl.slope/sl.stderr,
                    "top_bps":g.y[q==2].mean()*1e4,"bot_bps":g.y[q==0].mean()*1e4})
    out["predictors"]=pd.DataFrame(res)
    return out

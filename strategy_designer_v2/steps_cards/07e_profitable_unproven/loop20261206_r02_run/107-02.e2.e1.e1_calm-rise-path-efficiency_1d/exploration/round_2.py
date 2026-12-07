def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for c, ws in bars.items():
        allret = []
        for w, b in ws.items():
            allret.append(b["close"].pct_change().dropna())
        mu = pd.concat(allret).mean()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"]
            nxt = cl.shift(-1)/cl-1
            a = b["postRebalance_current_allocation"].fillna(0)
            inreg = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            df = pd.DataFrame({"coin":c,"win":w,"ts":pd.to_datetime(b["timestamp"]),"alloc":a,"nxt":nxt,"inreg":inreg,
                "gain":a*nxt,"mkt":a*mu,"fc":b["forecast"],
                "past10":cl/cl.shift(10)-1,"past20":cl/cl.shift(20)-1,
                "eff10":(cl-cl.shift(10))/cl.diff().abs().rolling(10).sum(),
                "eff20":(cl-cl.shift(20))/cl.diff().abs().rolling(20).sum(),
                "dhigh20":cl/cl.rolling(20).max()-1,
                "f5":cl.shift(-5)/cl-1,"f10":cl.shift(-10)/cl-1,
                "pos":np.arange(len(b)),"mu":mu})
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.inreg].copy()
    # day-clustered regression helper
    def dayreg(G, xs, y):
        g = G[xs+[y,"ts"]].dropna()
        d = g.groupby("ts").mean()
        X = np.column_stack([np.ones(len(d))]+[d[x].values for x in xs])
        Y = d[y].values
        beta, *_ = np.linalg.lstsq(X, Y, rcond=None)
        res = Y - X@beta
        s2 = res@res/(len(Y)-X.shape[1])
        se = np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
        return {"days":len(d), **{f"t_{x}":beta[i+1]/se[i+1] for i,x in enumerate(xs)}}
    res=[]
    for h in [5,10]:
        G = R[R.pos % h == 0].copy()
        G["y"] = G["f%d"%h]-G.mu*h
        G["up"] = (G.past10>0).astype(float)
        Gp = G[G.past10>0]
        Gn = G[G.past10<=0]
        res.append({"h":h,"set":"all","model":"up(sign of past10)",**dayreg(G,["up"],"y")})
        res.append({"h":h,"set":"all","model":"eff10+past10",**dayreg(G,["eff10","past10"],"y")})
        res.append({"h":h,"set":"all","model":"dhigh20+past10",**dayreg(G,["dhigh20","past10"],"y")})
        res.append({"h":h,"set":"past10>0","model":"eff10",**dayreg(Gp,["eff10"],"y")})
        res.append({"h":h,"set":"past10>0","model":"dhigh20",**dayreg(Gp,["dhigh20"],"y")})
        res.append({"h":h,"set":"past10>0","model":"eff20",**dayreg(Gp,["eff20"],"y")})
        res.append({"h":h,"set":"past10<=0","model":"eff10",**dayreg(Gn,["eff10"],"y")})
        res.append({"h":h,"set":"past10<=0","model":"dhigh20",**dayreg(Gn,["dhigh20"],"y")})
        out[f"mean excess h{h} by past10 sign"] = G.groupby(G.past10>0).agg(n=("y","size"),mean_bps=("y",lambda x:x.mean()*1e4),t=("y",lambda x:stats.ttest_1samp(x.dropna(),0).statistic))
        out[f"mean excess h{h} by eff10 quintile"] = G.groupby(pd.qcut(G.eff10.rank(method="first"),5,labels=False)).agg(n=("y","size"),eff=("eff10","mean"),mean_bps=("y",lambda x:x.mean()*1e4))
    out["regressions (day-averaged)"] = pd.DataFrame(res)
    # book gain by forecast tercile when in position and by past10 bucket
    P = R[(R.alloc.abs()>1e-6)&R.nxt.notna()].copy()
    P["fc_q"] = pd.qcut(P.fc.rank(method="first"),3,labels=False)
    out["book gain by forecast tercile"] = P.groupby("fc_q").agg(n=("gain","size"),fc=("fc","mean"),alloc=("alloc","mean"),gain_bps=("gain",lambda x:x.mean()*1e4),nxt_bps=("nxt",lambda x:x.mean()*1e4))
    # book without BTC/ETH
    day = R[R.nxt.notna()].groupby("ts").agg(gain=("gain","mean"),mkt=("mkt","mean"))
    sub = R[R.nxt.notna() & ~R.coin.isin(["BTCUSD","ETHUSD"])].groupby("ts").agg(gain=("gain","mean"),mkt=("mkt","mean"))
    out["book ex BTC ETH"] = pd.Series({"days":len(sub),"mean_bps":sub.gain.mean()*1e4,"sharpe":sub.gain.mean()/sub.gain.std()*np.sqrt(365),"timing_bps":(sub.gain-sub.mkt).mean()*1e4,"t_timing":stats.ttest_1samp(sub.gain-sub.mkt,0).statistic})
    # timing by coin
    R2 = R[R.nxt.notna()]
    out["timing by coin"] = R2.groupby("coin").apply(lambda x: pd.Series({"timing_bps":(x.gain-x.mkt).mean()*1e4,"t":stats.ttest_1samp(x.gain-x.mkt,0).statistic,"n":len(x)}))
    return out

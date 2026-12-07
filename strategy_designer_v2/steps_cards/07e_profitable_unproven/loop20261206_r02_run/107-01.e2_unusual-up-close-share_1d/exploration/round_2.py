def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        allc = []
        for w, b in wins.items():
            allc.append(pd.Series(b["close"].astype(float).values).pct_change().dropna())
        mean_d = pd.concat(allc).mean()
        g10 = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            g10.append((c.shift(-10)/c-1)[::10].dropna())
        m10 = pd.concat(g10).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            lr = np.log(c).diff()
            up = (c.diff() > 0).astype(float)
            vol20 = lr.rolling(20).std()
            d = pd.DataFrame({"coin":coin,"win":w,"i":np.arange(len(b)),
                "date":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "inreg":((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values,
                "ex":(up.rolling(20).mean()-up.rolling(60).mean()).values,
                "ret20":(c/c.shift(20)-1).values,
                "ret60":(c/c.shift(60)-1).values,
                "z20":(np.log(c/c.shift(20))/(vol20*np.sqrt(20))).values,
                "dist200":(c/c.rolling(200,min_periods=200).mean()-1).values,
                "f10":(c.shift(-10)/c-1).values - m10,
                "f5":(c.shift(-5)/c-1).values,
                "pos":b["postRebalance_current_allocation"].astype(float).values,
                "r1":(c.shift(-1)/c-1).values,"mean_d":mean_d})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    G = D[D.inreg & (D.i % 10 == 0)].dropna(subset=["ex","ret20","f10","z20","ret60"]).copy()
    P = G.groupby("date")[["ex","ret20","ret60","z20","dist200","f10"]].mean().dropna(subset=["ex","ret20","f10"])
    def tt(cols):
        X = np.column_stack([np.ones(len(P))]+[P[c].values for c in cols])
        y = P.f10.values
        b,_,_,_ = np.linalg.lstsq(X,y,rcond=None)
        e = y-X@b
        s2 = e@e/(len(y)-X.shape[1])
        se = np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
        return {c:b[k+1]/se[k+1] for k,c in enumerate(cols)}
    res = {}
    for cols in [["ex"],["ret20"],["ret60"],["z20"],["ex","ret20"],["z20","ex"],["ret20","ret60"]]:
        res["+".join(cols)] = pd.Series(tt(cols))
    out["datepooled_t_f10"] = pd.DataFrame(res).T
    out["n_cases_dates"] = pd.Series({"cases":len(G),"dates":len(P)})
    # z20 quintiles of excess 10d
    G["qz"] = pd.qcut(G.z20.rank(method="first"),5,labels=False)
    out["z20_q_excess10_pct"] = G.groupby("qz").agg(n=("z20","size"),z20=("z20","mean"),
        ret20=("ret20","mean"),ex=("ex","mean"),f10=("f10",lambda x:x.mean()*100))
    # ret20 tercile x ex split
    G["qr"] = pd.qcut(G.ret20.rank(method="first"),3,labels=False)
    G["hi_ex"] = G.ex > G.ex.median()
    out["ret20_x_ex_f10_pct"] = G.groupby(["qr","hi_ex"]).agg(n=("f10","size"),f10=("f10",lambda x:x.mean()*100))
    # excluding BTC, ETH
    H = G[~G.coin.isin(["BTCUSD","ETHUSD"])]
    out["noBTCETH_ret20_vs_f10"] = pd.Series({"n":len(H),
        "t_ret20":(lambda s:s.slope/s.stderr)(stats.linregress(H.ret20,H.f10)),
        "t_ex":(lambda s:s.slope/s.stderr)(stats.linregress(H.ex,H.f10))})
    # book daily: day-level gain timing vs drift, by window sign
    R = D[D.inreg & D.r1.notna()].copy()
    R["gain"]=R.pos*R.r1; R["drift"]=R.pos*R.mean_d
    day = R.groupby("date")[["gain","drift"]].mean()
    out["book_daily"] = pd.Series({"days":len(day),"mean_bps":day.gain.mean()*1e4,
        "drift_bps":day.drift.mean()*1e4,"timing_bps":(day.gain-day.drift).mean()*1e4,
        "t_timing":(day.gain-day.drift).mean()/((day.gain-day.drift).std()/np.sqrt(len(day)))})
    # gain by z20 at entry (in position coin-days)
    R2 = R.dropna(subset=["z20"]).copy()
    R2["qz"] = pd.qcut(R2.z20.rank(method="first"),5,labels=False)
    out["coinday_gain_by_z20q"] = R2.groupby("qz").agg(n=("gain","size"),z20=("z20","mean"),
        gain_bps=("gain",lambda x:x.mean()*1e4),r1_bps=("r1",lambda x:x.mean()*1e4),pos=("pos","mean"))
    return out

def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            r1 = np.r_[np.nan, c[1:]/c[:-1]-1]
            for H in (14, 28):
                for t in range(0, n, H):
                    if t+H >= n or t < 28: continue
                    past = r1[t-27:t+1]
                    if np.isnan(past).any(): continue
                    p28 = c[t]/c[t-28]-1
                    neg = -past[past<0]; pos = past[past>0]
                    ls = 1 - np.sort(neg)[::-1][:3].sum()/neg.sum() if neg.sum()>0 else np.nan
                    gs = 1 - np.sort(pos)[::-1][:3].sum()/pos.sum() if pos.sum()>0 else np.nan
                    rows.append(dict(coin=coin, w=w, H=H, p28=p28, ls=ls, gs=gs, vol=np.std(past),
                                     trend=b["regime_trend"].iloc[t], ag=b["regime_agitation"].iloc[t],
                                     date=str(pd.Timestamp(b["timestamp"].iloc[t]).date()),
                                     fwd=c[t+H]/c[t]-1))
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd"] - df.groupby(["coin","H"])["fwd"].transform("mean")
    df["reg"] = df["trend"]+"_"+df["ag"]
    def clus_ols(sub, xs):
        sub = sub.dropna(subset=xs+["ex"])
        if len(sub) < 10: return None
        X = np.column_stack([np.ones(len(sub))]+[sub[x].values for x in xs])
        y = sub["ex"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X@beta
        XtXi = np.linalg.pinv(X.T@X)
        S = np.zeros((X.shape[1],)*2)
        G = 0
        for d, idx in sub.reset_index(drop=True).groupby("date").indices.items():
            s = (X[idx]*e[idx][:,None]).sum(0); S += np.outer(s,s); G += 1
        V = XtXi@S@XtXi*G/(G-1)
        se = np.sqrt(np.diag(V))
        return dict(n=len(sub), days=G, **{f"b_{x}": round(beta[i+1],4) for i,x in enumerate(xs)},
                    **{f"t_{x}": round(beta[i+1]/se[i+1],2) for i,x in enumerate(xs)})
    res = []
    for H in (14, 28):
        for reg in ["falling_calm","choppy_calm","falling_agitated","rising_calm","rising_agitated","choppy_agitated","ALL"]:
            s = df[df.H==H] if reg=="ALL" else df[(df.H==H)&(df.reg==reg)]
            r = clus_ols(s, ["p28"]); 
            if r: res.append(dict(H=H, reg=reg, **r))
    out["ex on p28 by regime"] = pd.DataFrame(res)
    res = []
    for H in (14, 28):
        for reg in ["falling_calm","choppy_calm","ALL"]:
            s = df[(df.H==H)&(df.p28<0)]
            if reg!="ALL": s = s[s.reg==reg]
            r = clus_ols(s, ["p28","ls"])
            if r: res.append(dict(H=H, reg=reg, **r))
    out["falls: ex on p28 and loss-share"] = pd.DataFrame(res)
    # falling calm by window sign consistency
    s = df[(df.H==14)&(df.reg=="falling_calm")]
    out["falling calm H14 by window"] = s.groupby("w").agg(mean_ex=("ex", lambda x: round(x.mean()*100,2)), n=("ex","size"))
    s = df[(df.H==14)&(df.trend.isin(["falling"]))]
    out["falling any H14 by agitation"] = s.groupby("ag").agg(mean_ex=("ex", lambda x: round(x.mean()*100,2)), n=("ex","size"))
    # book's daily return by regime of coin-day
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy(); b["ts"]=pd.to_datetime(b["timestamp"]); b["d"]=b["ts"].dt.floor("D")
            g = b.groupby("d").last()
            g["nxt"] = g["close"].shift(-1)/g["close"]-1
            g["pos"] = g["postRebalance_current_allocation"]
            g["reg"] = g["regime_trend"]+"_"+g["regime_agitation"]
            dd.append(g[["nxt","pos","reg"]])
    dd = pd.concat(dd).dropna()
    dd["pnl"] = dd["pos"]*dd["nxt"]
    out["book pnl by regime"] = dd.groupby("reg").agg(pnl_bps=("pnl", lambda x: round(x.mean()*1e4,2)),
                                                     t=("pnl", lambda x: round(x.mean()/(x.std()/np.sqrt(len(x))),2)),
                                                     inpos=("pos", lambda x: round((x!=0).mean(),2)), n=("pnl","size"))
    return out

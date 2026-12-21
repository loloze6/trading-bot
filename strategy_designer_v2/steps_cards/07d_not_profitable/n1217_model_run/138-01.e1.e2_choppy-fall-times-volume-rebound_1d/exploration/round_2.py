def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d = data["days"][coin][w].copy()
            d["day"] = pd.to_datetime(d["day"]).dt.floor("D")
            m = d.merge(b[["day","regime_trend","regime_agitation","forecast","postRebalance_current_allocation","volume"]], on="day", how="left")
            m = m.sort_values("day").reset_index(drop=True)
            m["book_next"] = m["book_return"].shift(-1)
            m["coin_next"] = m["coin_return"].shift(-1)
            m["coin_next2"] = m["close"].shift(-2)/m["close"]-1
            m["ret1"] = m["close"].pct_change()
            m["ret5"] = m["close"]/m["close"].shift(5)-1
            m["prior4"] = m["close"].shift(1)/m["close"].shift(5)-1
            sd = m["ret1"].rolling(20).std()
            m["sd20"] = sd
            m["z5"] = m["ret5"]/(sd*np.sqrt(5))
            m["zp4"] = m["prior4"]/(sd*2)
            m["coin"]=coin; m["wn"]=int(w[1:])
            rows.append(m)
    A = pd.concat(rows, ignore_index=True)
    A = A[A["book_next"].notna()]
    R = A[A["regime_trend"]=="choppy"].copy()
    R["held"] = R["postRebalance_current_allocation"].abs()>1e-9
    R["sig"] = R["forecast"]>0
    out = {}
    q = R.loc[R.held,"ret5"].quantile([.25,.5]).values
    R["low5"] = R["ret5"]<=q[1]
    def s(x):
        x = x.dropna()
        return pd.Series({"n":len(x),"mean_bps":x.mean()*1e4,"t":stats.ttest_1samp(x,0).statistic if len(x)>2 else np.nan})
    out["coin_next: low5 x sig"] = R.groupby(["low5","sig"]).coin_next.apply(s).unstack().round(2)
    out["coin_next2: low5 x sig"] = R.groupby(["low5","sig"]).coin_next2.apply(s).unstack().round(2)
    # prior 4 days (excluding signal day) alone vs with signal
    R["p4neg"] = R["prior4"]<0
    out["coin_next: prior4<0 x sig"] = R.groupby(["p4neg","sig"]).coin_next.apply(s).unstack().round(2)
    # graded: held by z5 quintile
    H = R[R.held].copy()
    H["z5q"] = pd.qcut(H["z5"],5,labels=False,duplicates="drop")
    out["held by z5 quintile"] = H.groupby("z5q").agg(n=("book_next","size"),book_bps=("book_next",lambda x:x.mean()*1e4),coin_bps=("coin_next",lambda x:x.mean()*1e4),coin2_bps=("coin_next2",lambda x:x.mean()*1e4),z5=("z5","mean")).round(2)
    # simulated books
    def book(mask):
        X = R.copy(); X["r"] = np.where(mask & X.held, X.book_next, 0.0)
        bk = X.groupby(["wn","day"]).r.mean().reset_index().sort_values(["wn","day"])
        r = bk.r.values; v = np.cumprod(1+r); dd = (v/np.maximum.accumulate(v)-1).min()
        yr = v[-1]**(365/len(r))-1
        sh = r.mean()/r.std()*np.sqrt(365)
        wl = []
        for wn in bk.wn.unique():
            rr = bk[bk.wn!=wn].r; wl.append(rr.mean()/rr.std()*np.sqrt(365))
        return pd.Series({"yr":yr,"maxdd":dd,"calmar":yr/abs(dd),"sharpe":sh,"minLOO":min(wl),"held_cd":int((mask&X.held).sum())})
    out["sim books"] = pd.DataFrame({
        "base": book(pd.Series(True,index=R.index)),
        "ret5<=median": book(R.low5),
        "ret5<=q25": book(R.ret5<=q[0]),
        "prior4<0": book(R.p4neg),
        "not calm": book(R.regime_agitation!="calm"),
        "agitated only": book(R.regime_agitation=="agitated"),
    }).T.round(3)
    # w18 losses by ret5 half
    out["w17-18 held by low5"] = H[H.wn>=17].groupby("low5").agg(n=("book_next","size"),sum=("book_next","sum"),mean_bps=("book_next",lambda x:x.mean()*1e4)).round(4)
    return out

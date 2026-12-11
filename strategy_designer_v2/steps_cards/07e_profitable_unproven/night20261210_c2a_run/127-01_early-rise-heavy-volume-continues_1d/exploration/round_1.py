def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    # ---------- book decomposition on regime days ----------
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d = b.groupby("day").agg(close=("close","last"), val=("postRebalance_total_value","last"),
                                     pos=("postRebalance_current_allocation","last"),
                                     trend=("regime_trend","last"), agit=("regime_agitation","last")).reset_index()
            d["cret"] = d["close"].shift(-1)/d["close"]-1
            d["bret"] = d["val"].shift(-1)/d["val"]-1
            d["coin"] = coin; d["w"] = w
            rows.append(d)
    D = pd.concat(rows)
    D = D[D["trend"]=="rising"].dropna(subset=["cret","bret"])
    cmean = D.groupby("coin")["cret"].mean()  # rising-day mean (approx)
    allmean = {}
    for coin, ws in data["days"].items():
        allmean[coin] = pd.concat([x["coin_return"] for x in ws.values()]).mean()
    D["drift_part"] = D["pos"]*D["coin"].map(allmean)
    D["year"] = D["day"].dt.year
    daily = D.groupby("day").agg(b=("bret","mean"), drift=("drift_part","mean"), hold=("cret","mean"))
    out["book_vs_drift"] = pd.Series({"book_mean_bps":daily.b.mean()*1e4, "drift_part_bps":daily.drift.mean()*1e4,
        "hold_mean_bps":daily.hold.mean()*1e4, "days":len(daily),
        "book_sharpe":daily.b.mean()/daily.b.std()*np.sqrt(365), "hold_sharpe":daily.hold.mean()/daily.hold.std()*np.sqrt(365)})
    D["contrib"] = D["bret"]
    out["by_coin"] = D.groupby("coin").agg(days=("bret","size"), sum_bret=("bret","sum"), mean_bps=("bret", lambda x: x.mean()*1e4),
                                           hold_bps=("cret", lambda x: x.mean()*1e4), inpos=("pos", lambda x:(x>0).mean()))
    out["by_window"] = D.groupby("w").agg(days=("bret","size"), mean_bps=("bret", lambda x: x.mean()*1e4),
                                          hold_bps=("cret", lambda x: x.mean()*1e4))
    out["by_agit"] = D.groupby("agit").agg(days=("bret","size"), mean_bps=("bret", lambda x: x.mean()*1e4),
                                           hold_bps=("cret", lambda x: x.mean()*1e4), inpos=("pos", lambda x:(x>0).mean()))
    # ---------- signal grids ----------
    recs = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            c = b["close"].astype(float).reset_index(drop=True); v = b["volume"].astype(float).reset_index(drop=True)
            r = c.pct_change()
            vr = v/ v.shift(1).rolling(30).mean()
            dist = (c/c.rolling(20).mean()-1)/r.rolling(20).std()
            ret20 = c/c.shift(20)-1
            sd20 = r.rolling(20).std()*np.sqrt(20)
            t = b["regime_trend"].reset_index(drop=True); a = b["regime_agitation"].reset_index(drop=True)
            f = b["forecast"].reset_index(drop=True)
            n = len(c)
            for h in (1,3,5,10,20):
                for i in range(0, n-h, h):
                    recs.append((coin,w,h,i,c[i+h]/c[i]-1,vr[i],dist[i],ret20[i]/sd20[i] if sd20[i]>0 else np.nan,t[i],a[i],f[i]))
    G = pd.DataFrame(recs, columns=["coin","w","h","i","ret","vr","dist","str20","trend","agit","fc"])
    mh = G.groupby(["coin","h"])["ret"].mean().rename("mh")
    G = G.join(mh, on=["coin","h"]); G["ex"] = G["ret"]-G["mh"]
    R = G[(G.trend=="rising")].dropna(subset=["vr","dist"])
    def tt(x): 
        return pd.Series({"n":len(x),"mean_ex_%":x.mean()*100,"t":x.mean()/x.std()*np.sqrt(len(x)) if len(x)>2 else np.nan})
    out["h_burst_vs_not"] = R.assign(burst=R.vr>1).groupby(["h","burst"])["ex"].apply(tt).unstack()
    R5 = R[R.h==5].copy()
    R5["dq"] = pd.qcut(R5["dist"],5,labels=False)
    R5["vq"] = pd.qcut(R5["vr"],5,labels=False)
    out["h5_by_dist_q_burst"] = R5[R5.vr>1].groupby("dq")["ex"].apply(tt).unstack()
    out["h5_by_dist_q_all"] = R5.groupby("dq")["ex"].apply(tt).unstack()
    out["h5_by_vol_q"] = R5.groupby("vq")["ex"].apply(tt).unstack()
    out["h5_dist_q_ranges"] = R5.groupby("dq")["dist"].agg(["min","max"])
    R10 = R[R.h==10].copy(); R10["dq"]=pd.qcut(R10["dist"],5,labels=False)
    out["h10_by_dist_q_burst"] = R10[R10.vr>1].groupby("dq")["ex"].apply(tt).unstack()
    out["h5_burst_by_agit"] = R5[R5.vr>1].groupby("agit")["ex"].apply(tt).unstack()
    out["corr_h5_rising"] = pd.Series({"dist_ex": stats.spearmanr(R5.dist,R5.ex)[0], "vr_ex": stats.spearmanr(R5.vr,R5.ex)[0],
                                       "str20_ex": stats.spearmanr(R5.str20,R5.ex,nan_policy="omit")[0]})
    return out

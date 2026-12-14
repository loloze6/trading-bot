def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; trades = data["trades"]
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            b["ret1"] = c.pct_change()
            b["vr"] = v / v.shift(1).rolling(30, min_periods=30).mean()
            b["next1"] = c.shift(-1)/c - 1
            for h in (1,2,3,5,10,20):
                b[f"f{h}"] = c.shift(-h)/c - 1
            b["pos"] = b["postRebalance_current_allocation"].astype(float)
            b["gain"] = b["pos"]*b["next1"]
            b["rc"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["coin"]=coin; b["w"]=w; b["i"]=np.arange(len(b))
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    # coin mean daily return over all windows
    cm = B.groupby("coin")["next1"].mean()
    B["drift_gain"] = B["pos"]*B["coin"].map(cm)
    R = B[B["rc"]]
    # book contribution per coin, per window, per year
    g = R.groupby("coin").agg(days=("gain","size"), inpos=("pos", lambda x:(x>0).sum()),
                              gain_sum=("gain","sum"), drift_sum=("drift_gain","sum"))
    out["by_coin"] = g
    out["by_window"] = R.groupby("w").agg(days=("gain","size"), gain_sum=("gain","sum"), drift_sum=("drift_gain","sum"))
    out["by_year"] = R.groupby("year").agg(days=("gain","size"), gain_sum=("gain","sum"), drift_sum=("drift_gain","sum"))
    out["total_gain_vs_drift"] = pd.Series({"gain":R["gain"].sum(),"drift":R["drift_gain"].sum()})
    # gain by days since entry (holding day)
    R2 = B.copy()
    R2["inp"] = R2["pos"]>0
    def age(s):
        a=[];k=0
        for x in s:
            k = k+1 if x else 0; a.append(k)
        return pd.Series(a, index=s.index)
    R2["age"] = R2.groupby(["coin","w"])["inp"].transform(age)
    out["gain_by_hold_day"] = R2[R2["inp"]].groupby(R2["age"].clip(upper=8)).agg(n=("gain","size"), mean=("gain","mean"), sum=("gain","sum"), ret=("next1","mean"))
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c,ws in trades.items() for w,t in ws.items() if len(t)], ignore_index=True)
    p = T["net_profit_loss_percent"].astype(float).sort_values(ascending=False)
    out["trades"] = pd.Series({"n":len(p),"sum":p.sum(),"top5":p.head(5).sum(),"top10":p.head(10).sum(),"median":p.median(),"win":(p>0).mean()})
    # event study: rising calm up days, by vr bucket, forward returns at horizons, non-overlapping grid per h
    E = B[B["rc"] & (B["ret1"]>0) & B["vr"].notna()].copy()
    E["vb"] = pd.cut(E["vr"], [0,0.7,1,1.5,2,3,100])
    res = []
    for h in (1,2,3,5,10,20):
        drift = B[B["i"]%h==0].groupby("coin")[f"f{h}"].mean()
        x = E[E["i"]%h==0].copy()
        x["ex"] = x[f"f{h}"] - x["coin"].map(drift)
        for vb, gg in x.groupby("vb", observed=True):
            s = gg["ex"].dropna()
            res.append({"h":h,"vb":str(vb),"n":len(s),"mean":s.mean(),"t":s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan})
    out["upday_vr_horizon"] = pd.DataFrame(res)
    # all rising calm days (any day) by vr bucket and ret sign, h=5
    A = B[B["rc"] & B["vr"].notna() & B["ret1"].notna() & (B["i"]%5==0)].copy()
    A["vb"] = pd.cut(A["vr"], [0,1,2,100]); A["up"]=A["ret1"]>0
    d5 = B[B["i"]%5==0].groupby("coin")["f5"].mean()
    A["ex"]=A["f5"]-A["coin"].map(d5)
    out["rc_vr_by_sign_h5"] = A.groupby(["up","vb"],observed=True)["ex"].agg(["size","mean"])
    # heavy days with size of the 1-day return
    H = B[B["rc"] & (B["vr"]>=2) & (B["ret1"]>0)].copy()
    H["rb"] = pd.qcut(H["ret1"], 3, duplicates="drop")
    out["heavy_by_ret1"] = H.groupby("rb",observed=True)[["f1","f3","f5","f10"]].mean().assign(n=H.groupby("rb",observed=True).size())
    out["heavy_by_coin"] = H.groupby("coin")[["f5","f10"]].agg(["size","mean"])
    return out

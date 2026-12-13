def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; days = data["days"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        allr = []
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(c)
            for i in range(0, n - 2, 2):
                allr.append(c[i+2]/c[i]-1)
        drift[coin] = np.mean(allr) if allr else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True).copy()
            c = df["close"]; r = c.pct_change()
            sd = r.rolling(20, min_periods=10).std().shift(1)
            df["z1"] = r / sd
            rng = (df["high"]-df["low"]).replace(0, np.nan)
            df["cl"] = (c-df["low"])/rng
            df["vr"] = df["volume"]/df["volume"].rolling(20, min_periods=10).mean().shift(1)
            df["z5"] = (c/c.shift(5)-1)/(sd*np.sqrt(5))
            df["z10"] = (c/c.shift(10)-1)/(sd*np.sqrt(10))
            df["dh20"] = c/df["high"].rolling(20, min_periods=10).max()-1
            df["wid"] = (rng/c.shift(1))/sd
            df["gap"] = (df["open"]/c.shift(1)-1)/sd
            df["upwick"] = (df["high"]-np.maximum(df["open"],c))/rng
            df["fwd2"] = c.shift(-2)/c-1
            df["fwd1"] = c.shift(-1)/c-1
            df["fwd5"] = c.shift(-5)/c-1
            df["wd"] = pd.to_datetime(df["timestamp"]).dt.weekday
            df["yr"] = pd.to_datetime(df["timestamp"]).dt.year
            df["rc"] = (df["regime_trend"]=="rising")&(df["regime_agitation"]=="calm")
            df["grid"] = (np.arange(len(df)) % 2 == 0)
            df["pos"] = df["postRebalance_current_allocation"]
            df["coin"]=coin; df["w"]=w
            df["day"]=pd.to_datetime(df["timestamp"]).dt.floor("D")
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["drift"] = A["coin"].map(drift)
    A["u2"] = -(A["fwd2"]-A["drift"])
    G = A[A["rc"] & A["grid"] & A["fwd2"].notna()].copy()
    out = {}
    out["n_rc_grid"] = len(G)
    out["u2_all_rc_mean_bps"] = G["u2"].mean()*1e4
    def tt(s, d):
        s2 = pd.DataFrame({"u":s,"d":d}).groupby("d")["u"].sum()
        m = s.mean(); 
        se = np.sqrt((( s2 - s2.mean()*0 - m*pd.DataFrame({"d":d}).groupby("d").size())**2).sum())/len(s)
        return m/se if se>0 else np.nan
    def qtab(f, q=5):
        g = G[G[f].notna()].copy()
        g["q"] = pd.qcut(g[f].rank(method="first"), q, labels=False)
        res = g.groupby("q").apply(lambda x: pd.Series({"lo":x[f].min(),"hi":x[f].max(),"n":len(x),
            "u2_bps":x["u2"].mean()*1e4,"t":tt(x["u2"],x["day"])}))
        return res
    for f in ["z1","cl","vr","z5","z10","dh20","wid","gap","upwick"]:
        out["q_"+f] = qtab(f)
    out["by_wd"] = G.groupby("wd").apply(lambda x: pd.Series({"n":len(x),"u2_bps":x["u2"].mean()*1e4,"t":tt(x["u2"],x["day"])}))
    out["by_coin"] = G.groupby("coin").apply(lambda x: pd.Series({"n":len(x),"u2_bps":x["u2"].mean()*1e4,"t":tt(x["u2"],x["day"])}))
    # book
    R = A[A["rc"]].copy()
    R["held_short"] = R["pos"]<0
    R["coin_next"] = R["fwd1"]
    out["book_held"] = R.groupby("held_short").apply(lambda x: pd.Series({"n":len(x),"next1_bps":x["coin_next"].mean()*1e4,"posmean":x["pos"].mean()}))
    # signal bar vs holding days after
    R["sig"] = (R["forecast"]<0)
    out["sig_vs_not_fwd"] = R.groupby("sig").apply(lambda x: pd.Series({"n":len(x),"f1":x["fwd1"].mean()*1e4,"f2":x["fwd2"].mean()*1e4,"f5":x["fwd5"].mean()*1e4}))
    tr = []
    for coin, ws in data["trades"].items():
        for w, t in ws.items():
            t=t.copy(); t["coin"]=coin; tr.append(t)
    T = pd.concat(tr, ignore_index=True) if tr else pd.DataFrame()
    if len(T):
        T["dur_d"]=T["duration_minutes"]/1440
        out["trades"] = pd.Series({"n":len(T),"mean_pl":T["profit_loss_percent"].mean(),"mean_net":T["net_profit_loss_percent"].mean(),
            "med_dur":T["dur_d"].median(),"mean_dur":T["dur_d"].mean(),"win":(T["profit_loss_percent"]>0).mean()})
        out["trades_by_dur"] = T.groupby(pd.cut(T["dur_d"],[0,1.5,2.5,4,8,100])).agg(n=("profit_loss_percent","size"),pl=("profit_loss_percent","mean"),net=("net_profit_loss_percent","mean"))
    return out

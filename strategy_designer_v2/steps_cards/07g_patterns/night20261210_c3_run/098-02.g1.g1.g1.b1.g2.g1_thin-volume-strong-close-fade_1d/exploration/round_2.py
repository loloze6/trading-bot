def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []; drift = {}
    for coin, ws in bars.items():
        allr = []
        for w, df in ws.items():
            c = df["close"].values
            for i in range(0, len(c) - 2, 2):
                allr.append(c[i+2]/c[i]-1)
        drift[coin] = np.mean(allr) if allr else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True).copy()
            c = df["close"]; r = c.pct_change()
            sd = r.rolling(20, min_periods=10).std().shift(1)
            rng = (df["high"]-df["low"]).replace(0, np.nan)
            df["r1"] = r
            df["z1"] = r/sd
            df["cl"] = (c-df["low"])/rng
            df["vr"] = df["volume"]/df["volume"].rolling(20, min_periods=10).mean().shift(1)
            df["lvr"] = np.log(df["vr"])
            df["vr5"] = df["volume"].rolling(5).mean()/df["volume"].rolling(20, min_periods=10).mean().shift(5)
            up = (r > 0) & (df["cl"] >= 0.75) & (df["vr"] < 1)
            df["sig"] = up
            df["nsig5"] = up.astype(float).rolling(5, min_periods=1).sum().shift(1)
            df["nup5"] = (r > 0).astype(float).rolling(5, min_periods=1).sum()
            df["fwd2"] = c.shift(-2)/c-1
            df["fwd1"] = c.shift(-1)/c-1
            df["fwd4"] = c.shift(-4)/c-1
            df["rc"] = (df["regime_trend"]=="rising")&(df["regime_agitation"]=="calm")
            df["grid"] = (np.arange(len(df)) % 2 == 0)
            df["coin"]=coin; df["w"]=w
            df["yr"]=pd.to_datetime(df["timestamp"]).dt.year
            df["day"]=pd.to_datetime(df["timestamp"]).dt.floor("D")
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["drift"] = A["coin"].map(drift)
    A["u2"] = -(A["fwd2"]-A["drift"])
    G = A[A["rc"] & A["grid"] & A["fwd2"].notna()].copy()
    def tt(x):
        s = x["u2"]; m = s.mean()
        d = x.groupby("day")["u2"].apply(lambda v: (v-m).sum())
        se = np.sqrt((d**2).sum())/len(s)
        return pd.Series({"n":len(s),"days":x["day"].nunique(),"u2_bps":m*1e4,"t":m/se if se>0 else np.nan})
    out = {}
    G["vq"] = pd.qcut(G["vr"].rank(method="first"), 5, labels=False)
    G["updn"] = np.where(G["r1"]>0, "up", "down")
    out["vq_x_updn"] = G.groupby(["updn","vq"]).apply(tt)
    G["clh"] = np.where(G["cl"]>=0.5, "hi", "lo")
    out["vq_x_clh"] = G.groupby(["clh","vq"]).apply(tt)
    out["vq_by_year"] = G.groupby(["yr", pd.cut(G["vr"],[0,0.6,1.0,1.5,100])]).apply(tt)
    out["vr5_q"] = G.assign(q=pd.qcut(G["vr5"].rank(method="first"),5,labels=False)).groupby("q").apply(tt)
    out["corr_lvr_u2"] = pd.Series({"spearman": G[["lvr","u2"]].corr(method="spearman").iloc[0,1], "n": G["lvr"].notna().sum()})
    S = G[G["sig"]]
    out["sig_by_nsig5"] = S.groupby(S["nsig5"].clip(upper=2)).apply(tt)
    out["sig_by_nup5"] = S.groupby(S["nup5"].clip(lower=2)).apply(tt)
    # book losses: 1-day trades and long trades
    tr=[]
    for coin, ws in data["trades"].items():
        for w,t in ws.items():
            t=t.copy(); t["coin"]=coin; t["w"]=w; tr.append(t)
    T=pd.concat(tr,ignore_index=True)
    T["dur_d"]=T["duration_minutes"]/1440
    T["db"]=pd.cut(T["dur_d"],[0,1.5,2.5,4,100])
    out["trades_db_coin"]=T.groupby(["db"]).agg(n=("coin","size"),pl=("profit_loss_percent","mean"),med=("profit_loss_percent","median"),
        exitf=("exit_forecast","mean"),entf=("entry_forecast","mean"))
    return out

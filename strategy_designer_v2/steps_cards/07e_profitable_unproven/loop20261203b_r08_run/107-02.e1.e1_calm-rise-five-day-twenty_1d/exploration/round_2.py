def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            ts = pd.to_datetime(b["timestamp"])
            reg = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="calm")
            r1 = c.pct_change()
            r5 = c/c.shift(5)-1
            sd60 = r1.rolling(60, min_periods=20).std()
            up = (c.diff()>0).astype(float)
            df = pd.DataFrame({"coin":coin,"w":w,"year":ts.dt.year,"day":ts.dt.floor("D"),"reg":reg,
                "r5":r5,"r5z":r5/(sd60*np.sqrt(5)),
                "fcz":(r5-r5.rolling(60,min_periods=20).mean())/r5.rolling(60,min_periods=20).std(),
                "up10":up.rolling(10).mean(),"up5":up.rolling(5).mean(),
                "dist200":c/c.rolling(200,min_periods=100).mean()-1 if len(c)>100 else np.nan,
                "r60":c/c.shift(60)-1,"vol":sd60,
                "pos":b["postRebalance_current_allocation"].astype(float),
                "fc":b["forecast"].astype(float),"i":np.arange(len(b))})
            for h in [5,10,20]:
                df[f"f{h}"] = c.shift(-h)/c-1
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    def clus_t(x, y, g):
        X = np.column_stack([np.ones(len(x)), x]); beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X@beta; XtXi = np.linalg.inv(X.T@X)
        meat = np.zeros((2,2))
        for k in np.unique(g):
            m = g==k; s = X[m].T@e[m]; meat += np.outer(s,s)
        G = len(np.unique(g)); n=len(y)
        V = XtXi@meat@XtXi*(G/(G-1))*((n-1)/(n-2))
        return beta[1], beta[1]/np.sqrt(V[1,1])
    res = []
    for h in [5,10,20]:
        mu = D[(D.i%h==0)&D[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        for off in ([0] if h==5 else [0, h//2]):
            G = D[((D.i-off)%h==0)&D.reg&D[f"f{h}"].notna()].copy()
            G["ex"] = G[f"f{h}"]-G.coin.map(mu)
            for var in ["r5","r5z","fcz","fc","up10","up5","dist200","r60"]:
                x = G[[var,"ex","day"]].dropna()
                if len(x)>15:
                    s,t = clus_t(x[var].values, x["ex"].values, x["day"].values)
                    res.append({"h":h,"off":off,"var":var,"n":len(x),"days":x.day.nunique(),"slope":s,"t":t})
    out["graded_clustered"] = pd.DataFrame(res)
    # r5 effect by coin and year on 10-day grid
    mu10 = D[(D.i%10==0)&D.f10.notna()].groupby("coin")["f10"].mean()
    G = D[(D.i%10==0)&D.reg&D.f10.notna()&D.r5.notna()].copy()
    G["ex"] = G.f10-G.coin.map(mu10)
    G["pos_r5"] = G.r5>0
    out["r5_sign_f10"] = G.groupby("pos_r5").agg(n=("ex","size"),ex=("ex","mean"),f10=("f10","mean"),r5=("r5","mean"))
    out["r5_by_coin"] = G.groupby("coin").apply(lambda x: pd.Series({"n":len(x),"corr":x.r5.corr(x.ex)}))
    out["r5_by_year"] = G.groupby("year").apply(lambda x: pd.Series({"n":len(x),"corr":x.r5.corr(x.ex)}))
    # multiple regression r5 + up10 on 10 grid
    x = G[["r5","up10","vol","ex"]].dropna()
    X = np.column_stack([np.ones(len(x)), x.r5, x.up10])
    beta,_,_,_ = np.linalg.lstsq(X, x.ex.values, rcond=None)
    e = x.ex.values-X@beta; V = np.linalg.inv(X.T@X)*e.var(ddof=3)
    out["multi_r5_up10_f10"] = pd.Series({"n":len(x),"b_r5":beta[1],"t_r5":beta[1]/np.sqrt(V[1,1]),
        "b_up10":beta[2],"t_up10":beta[2]/np.sqrt(V[2,2])})
    # position vs vol: does sizing carry book? corr of pos with r5z and vol in regime
    R = D[D.reg]
    out["pos_corr"] = pd.Series({"pos_vs_vol":R.pos.corr(R.vol),"pos_vs_r5":R.pos.corr(R.r5),
        "share_days_fc_pos":(R.fc>0).mean(),"share_days_pos":(R.pos>0.01).mean()})
    return out

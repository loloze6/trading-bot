def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            b["ret1"] = c.pct_change()
            b["ret5p"] = c/c.shift(5)-1
            b["vr"] = v / v.shift(1).rolling(30, min_periods=30).mean()
            b["next1"] = c.shift(-1)/c - 1
            for h in (1,3,5,10):
                b[f"f{h}"] = c.shift(-h)/c - 1
            b["pos"] = b["postRebalance_current_allocation"].astype(float)
            b["gain"] = b["pos"]*b["next1"]
            b["rc"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["coin"]=coin; b["w"]=w; b["i"]=np.arange(len(b))
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    R = B[B["rc"]]
    # book daily (mean over coins in regime) with exclusions
    def book(df):
        d = df.groupby(["w","day"])["gain"].mean()
        return pd.Series({"days":len(d),"mean_bps":d.mean()*1e4,"sharpe":d.mean()/d.std()*np.sqrt(365)})
    out["book_all"]=book(R)
    out["book_noETH"]=book(R[R["coin"]!="ETHUSD"])
    out["book_no_w4"]=book(R[R["w"]!="w4"])
    out["book_noETH_no2017"]=book(R[(R["coin"]!="ETHUSD")&(R["year"]!=2017)])
    # graded tests on all rising calm days, non-overlapping grid per h
    res=[]
    for h in (3,5,10):
        drift = B[B["i"]%h==0].groupby("coin")[f"f{h}"].mean()
        x = R[(R["i"]%h==0)].dropna(subset=["ret1","vr",f"f{h}"]).copy()
        x["ex"]=x[f"f{h}"]-x["coin"].map(drift)
        for var in ("ret1","ret5p","vr"):
            xx = x.dropna(subset=[var])
            r,p = stats.spearmanr(xx[var], xx["ex"])
            res.append({"h":h,"var":var,"n":len(xx),"spearman":r,"p":p})
        # up days only: ret1 tercile and vr
        u = x[x["ret1"]>0].copy()
        u["rq"]=pd.qcut(u["ret1"],3,labels=["small","mid","big"])
        u["heavy"]=u["vr"]>=1.5
        for (rq,hv),g in u.groupby(["rq","heavy"],observed=True):
            s=g["ex"]
            res.append({"h":h,"var":f"up_{rq}_heavy{hv}","n":len(s),"spearman":s.mean(),"p":s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan})
        # all rc days by ret1 quintile (both signs)
        x["q"]=pd.qcut(x["ret1"],5,labels=False)
        for q,g in x.groupby("q"):
            s=g["ex"]
            res.append({"h":h,"var":f"allq{q}","n":len(s),"spearman":s.mean(),"p":s.mean()/(s.std()/np.sqrt(len(s)))})
    out["graded"]=pd.DataFrame(res)
    # big up day effect, excluding ETH, h5
    drift5 = B[B["i"]%5==0].groupby("coin")["f5"].mean()
    x = R[(R["i"]%5==0)].dropna(subset=["ret1","f5"]).copy()
    x["ex"]=x["f5"]-x["coin"].map(drift5)
    x["big"]=x["ret1"]>x["ret1"].quantile(0.8)
    out["big_by_coin_h5"]=x[x["big"]].groupby("coin")["ex"].agg(["size","mean"])
    out["big_by_year_h5"]=x[x["big"]].groupby("year")["ex"].agg(["size","mean"])
    out["big_vs_rest_noETH"]=x[x["coin"]!="ETHUSD"].groupby("big")["ex"].agg(["size","mean","std"])
    return out

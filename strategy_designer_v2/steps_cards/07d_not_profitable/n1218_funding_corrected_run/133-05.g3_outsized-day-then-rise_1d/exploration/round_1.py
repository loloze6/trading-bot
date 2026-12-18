def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    # book daily returns: mean over coins per day, within windows
    rows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy()
            d["coin"] = coin; d["w"] = w
            rows.append(d[["day","book_return","coin_return","coin","w"]])
    D = pd.concat(rows)
    D["wn"] = D["w"].str[1:].astype(int)
    bk = D.groupby(["wn","day"])[["book_return","coin_return"]].mean().reset_index().sort_values(["wn","day"])
    bk = bk.dropna()
    v = (1+bk["book_return"]).cumprod()
    dd = v/v.cummax()-1
    bk["dd"] = dd.values
    out["book_by_window"] = bk.groupby("wn").agg(days=("day","size"), book_mean_bps=("book_return",lambda x: x.mean()*1e4),
        hold_mean_bps=("coin_return",lambda x: x.mean()*1e4), min_dd=("dd","min"),
        book_sum=("book_return","sum"), hold_sum=("coin_return","sum"))
    out["deepest_dd"] = float(dd.min())
    # per-bar table: forward 5-day returns on grid, signal parts, regime
    recs = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            z = r1/sd20
            r20 = c/c.shift(20)-1
            f5 = c.shift(-5)/c-1
            df = pd.DataFrame({"coin":coin,"w":w,"z":z,"r20":r20,"f5":f5,"fc":b["forecast"],
                "alloc":b["postRebalance_current_allocation"],"tr":b["regime_trend"],"ag":b["regime_agitation"],
                "sd20":sd20,"pos":np.arange(len(b))})
            df = df[df["pos"]%5==0]
            recs.append(df)
    G = pd.concat(recs).dropna(subset=["f5","z"])
    G["drift"] = G.groupby("coin")["f5"].transform("mean")
    G["ex"] = G["f5"]-G["drift"]
    G["absz"] = G["z"].abs()
    G["dir"] = np.where(G["z"]>0,"up","down")
    G["zq"] = pd.qcut(G["absz"],3,labels=["small","mid","big"])
    def summ(g):
        return pd.Series({"n":len(g),"f5_mean%":g["f5"].mean()*100,"ex_mean%":g["ex"].mean()*100,
                          "t_ex":g["ex"].mean()/(g["ex"].std()/np.sqrt(len(g))) if len(g)>2 else np.nan})
    out["by_dir_size"] = G.groupby(["dir","zq"]).apply(summ)
    out["by_trend"] = G.groupby("tr").apply(summ)
    out["by_trend_size"] = G.groupby(["tr","zq"]).apply(summ)
    out["by_agit_size"] = G.groupby(["ag","zq"]).apply(summ)
    G["r20s"] = np.where(G["r20"]>0,"r20up","r20down")
    out["by_r20_dir_size"] = G.groupby(["r20s","dir","zq"]).apply(summ)
    # book daily return by trend regime (book days by coin)
    bars_r = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            g = b["postRebalance_current_allocation"].shift(1)*(b["close"].pct_change())
            bars_r.append(pd.DataFrame({"tr":b["regime_trend"].shift(1),"ag":b["regime_agitation"].shift(1),"g":g,"cr":b["close"].pct_change(),"al":b["postRebalance_current_allocation"].shift(1)}))
    B = pd.concat(bars_r).dropna()
    out["bar_gain_by_regime"] = B.groupby(["tr","ag"]).agg(n=("g","size"),gain_bps=("g",lambda x:x.mean()*1e4),
        coin_bps=("cr",lambda x:x.mean()*1e4),alloc=("al","mean"),gain_sd=("g","std"))
    out["alloc_stats"] = B["al"].describe()
    return out

def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=7
    rows=[]
    allgrid=[]
    for coin,wins in data["bars"].items():
        for w,b in wins.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].astype(float)
            r1=c.pct_change()
            b["ret30"]=c/c.shift(30)-1
            b["sd30"]=r1.rolling(30).std()
            b["z30"]=b["ret30"]/(b["sd30"]*np.sqrt(30))
            b["ret7"]=c/c.shift(7)-1
            b["z7"]=b["ret7"]/(b["sd30"]*np.sqrt(7))
            b["ret3"]=c/c.shift(3)-1
            b["z3"]=b["ret3"]/(b["sd30"]*np.sqrt(3))
            rng=(b["high"]-b["low"]).astype(float)
            b["clv"]=(c-b["low"])/rng.replace(0,np.nan)
            b["width"]=(rng/c)/(b["sd30"])
            b["hi20"]=c/c.rolling(20).max()-1
            b["lo20"]=c/c.rolling(20).min()-1
            b["pos20"]=(c-c.rolling(20).min())/(c.rolling(20).max()-c.rolling(20).min())
            b["vol_ratio"]=b["volume"]/b["volume"].rolling(30).mean()
            b["volchg"]=r1.rolling(10).std()/b["sd30"]
            b["fwd"]=c.shift(-H)/c-1
            b["wd"]=pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"]=coin; b["win"]=w
            g=b.iloc[::H]
            allgrid.append(g)
    G=pd.concat(allgrid)
    G=G.dropna(subset=["fwd"])
    G["drift"]=G.groupby("coin")["fwd"].transform("mean")
    G["sx"]=-(G["fwd"]-G["drift"])  # short-signed excess
    cc=G[(G.regime_trend=="choppy")&(G.regime_agitation=="calm")].copy()
    out={"n_cc_grid":len(cc),"n_all_grid":len(G),
         "cc_mean_sx":cc["sx"].mean(),"cc_t":stats.ttest_1samp(cc["sx"],0).statistic}
    def q(col,k=5):
        d=cc.dropna(subset=[col]).copy()
        d["q"]=pd.qcut(d[col],k,labels=False,duplicates="drop")
        a=d.groupby("q").agg(lo=(col,"min"),hi=(col,"max"),n=("sx","size"),mean_sx=("sx","mean"),sd=("sx","std"))
        a["t"]=a.mean_sx/(a.sd/np.sqrt(a.n))
        rho=stats.spearmanr(d[col],d["sx"])
        a.loc["rho","mean_sx"]=rho.correlation; a.loc["rho","t"]=rho.pvalue
        return a.drop(columns="sd")
    for col in ["z30","z7","z3","clv","width","hi20","lo20","pos20","vol_ratio","volchg","debug_info.components.scaled_fall.post_pipeline_value"]:
        out["q_"+col[-12:]]=q(col)
    w=cc.groupby("wd")["sx"].agg(["size","mean","std"]); w["t"]=w["mean"]/(w["std"]/np.sqrt(w["size"]))
    out["weekday"]=w
    out["by_coin"]=cc.groupby("coin")["sx"].agg(["size","mean"])
    out["by_win"]=cc.groupby("win")["sx"].agg(["size","mean"])
    return out

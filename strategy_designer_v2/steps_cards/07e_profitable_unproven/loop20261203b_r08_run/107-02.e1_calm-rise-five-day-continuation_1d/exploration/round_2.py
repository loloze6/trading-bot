def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for c in bars:
        for w in bars[c]:
            b = bars[c][w].copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            d = b.groupby(b["ts"].dt.floor("D")).last()
            d["coin"]=c; d["win"]=w; d["year"]=d.index.year
            d["inreg"]=(d["regime_trend"]=="rising")&(d["regime_agitation"]=="calm")
            r1 = d["close"].pct_change()
            d["r5"]=d["close"]/d["close"].shift(5)-1
            d["r20"]=d["close"]/d["close"].shift(20)-1
            d["vol20"]=r1.rolling(20).std()
            d["r5z"]=d["r5"]/(d["vol20"]*np.sqrt(5))
            d["up10"]=(r1>0).astype(float).rolling(10).mean()
            d["up20"]=(r1>0).astype(float).rolling(20).mean()
            for h in [5,10]:
                d[f"f{h}"]=d["close"].shift(-h)/d["close"]-1
            d["nxt"]=d["close"].shift(-1)/d["close"]-1
            d["bnxt"]=d["postRebalance_total_value"].shift(-1)/d["postRebalance_total_value"]-1
            d["pos"]=d["postRebalance_current_allocation"]
            d["p"]=np.arange(len(d))
            rows.append(d.reset_index().rename(columns={"ts":"day"}))
    D=pd.concat(rows,ignore_index=True)
    # slope t at h=10 for each grid offset and each predictor
    res=[]
    for h in [5,10]:
        for off in range(h):
            G=D[(D.p%h==off)]
            muh=G.groupby("coin")[f"f{h}"].mean()
            g=G[G.inreg].copy(); g["ex"]=g[f"f{h}"]-g.coin.map(muh)
            row={"h":h,"off":off}
            for x in ["r5","r5z","forecast","r20","up10","up20"]:
                gg=g.dropna(subset=["ex",x])
                if len(gg)>10 and gg[x].std()>0:
                    sl=stats.linregress(gg[x],gg.ex); row[x+"_t"]=sl.slope/sl.stderr
            row["n"]=len(g.dropna(subset=["ex"]))
            res.append(row)
    out["slope_t_by_offset"]=pd.DataFrame(res)
    # partial: up20 controlling r20, h=10 pooled over offsets (overlapping; descriptive)
    muh=D.groupby("coin")["f10"].mean()
    g=D[D.inreg].dropna(subset=["f10","up20","r20","r5"]).copy(); g["ex"]=g.f10-g.coin.map(muh)
    X=np.column_stack([np.ones(len(g)),g.up20,g.r20,g.r5]); beta=np.linalg.lstsq(X,g.ex,rcond=None)[0]
    out["pooled_overlap_ols_up20_r20_r5_coefs"]=pd.Series(beta,index=["c","up20","r20","r5"])
    # by coin: r5 tercile at h10 offset0 grid
    G=D[(D.p%10==0)&D.inreg].copy(); G["ex"]=G.f10-G.coin.map(muh)
    out["grid10_by_coin"]=G.dropna(subset=["ex"]).groupby("coin").agg(n=("ex","size"),ex_pct=("ex",lambda x:x.mean()*100),
        corr_r5=("ex",lambda x: np.corrcoef(x,G.loc[x.index,"r5"])[0,1] if len(x)>3 else np.nan))
    # top 10 book days: coin, window, pos, r5
    R=D[D.inreg].dropna(subset=["bnxt"])
    daily=R.groupby("day").bnxt.mean().sort_values(ascending=False)
    top=R[R.day.isin(daily.head(10).index)]
    out["top10_days_by_coin_win"]=top.groupby(["coin","win"]).agg(n=("bnxt","size"),sum_book=("bnxt","sum"),
        mean_nxt_pct=("nxt",lambda x:x.mean()*100),mean_pos=("pos","mean"),mean_r5_pct=("r5",lambda x:x.mean()*100))
    out["book_without_top10_days"]=pd.Series({"mean_bps":daily.iloc[10:].mean()*1e4,"t":stats.ttest_1samp(daily.iloc[10:],0).statistic})
    # forecast vs position, and next-day return by forecast bucket
    R2=R.copy(); R2["fq"]=pd.cut(R2.forecast,[-1,0.01,5,10,15,21])
    R2["ex"]=R2.nxt-R2.coin.map(D.groupby("coin").nxt.mean())
    out["by_forecast_bucket"]=R2.groupby("fq",observed=True).agg(n=("ex","size"),ex_bps=("ex",lambda x:x.mean()*1e4),
        pos=("pos","mean"),book_bps=("bnxt",lambda x:x.mean()*1e4))
    return out

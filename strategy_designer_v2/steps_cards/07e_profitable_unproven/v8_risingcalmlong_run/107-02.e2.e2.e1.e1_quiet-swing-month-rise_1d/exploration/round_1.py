def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; days = data["days"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].shift(-1)/b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            b["inreg"] = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="calm")
            b["sr"] = b.get("debug_info.components.swing_ratio.last_history_value")
            b["coin"] = c; b["win"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["bv1"] = b["postRebalance_total_value"].shift(-1)
            b["bookret"] = b["total_portfolio_value"].shift(-1)/b["postRebalance_total_value"] - 1
            b["fee"] = b["total_portfolio_value"]/b["postRebalance_total_value"]-1
            for h in (5,10,20,40):
                b[f"f{h}"] = b["close"].shift(-h)/b["close"] - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin mean daily return over all windows
    cm = B.groupby("coin")["ret1"].mean()
    B["cm1"] = B["coin"].map(cm)
    R = B[B["inreg"] & B["ret1"].notna()].copy()
    R["gain"] = R["pos"]*R["ret1"]
    R["mkt"] = R["pos"]*R["cm1"]
    out = {}
    # daily book on regime days (mean over coins per day)
    R["d"] = pd.to_datetime(R["timestamp"]).dt.floor("D")
    D = R.groupby("d").agg(gain=("gain","mean"), mkt=("mkt","mean"), hold=("ret1","mean"), pos=("pos","mean"))
    out["book regime days"] = pd.Series({"n days":len(D),"mean gain bps":D.gain.mean()*1e4,"t gain":D.gain.mean()/D.gain.std()*np.sqrt(len(D)),
        "market rise part bps":D.mkt.mean()*1e4,"timing bps":(D.gain-D.mkt).mean()*1e4,"t timing":(D.gain-D.mkt).mean()/(D.gain-D.mkt).std()*np.sqrt(len(D)),
        "hold mean bps":D.hold.mean()*1e4,"mean pos":D.pos.mean(),"sharpe book":D.gain.mean()/D.gain.std()*np.sqrt(365),"sharpe hold":D.hold.mean()/D.hold.std()*np.sqrt(365)})
    # by coin
    g = R.groupby("coin").agg(n=("gain","size"), gain_sum=("gain","sum"), mkt_sum=("mkt","sum"), hold_mean=("ret1","mean"), pos=("pos","mean"))
    g["cm1_bps"] = cm*1e4
    out["by coin"] = g
    out["by window"] = R.groupby("win").agg(n=("gain","size"), gain_sum=("gain","sum"), hold_sum=("ret1","sum"), pos=("pos","mean"))
    out["by year"] = R.groupby("year").agg(n=("gain","size"), gain_sum=("gain","sum"), hold_sum=("ret1","sum"), pos=("pos","mean"))
    # position vs forecast and vol
    out["pos by forecast bin"] = R.groupby(pd.cut(R["forecast"],[-0.01,0.01,1,2,3,4,6,20])).agg(n=("pos","size"), pos=("pos","mean"), ret=("ret1","mean"), gain=("gain","mean"))
    # grid tests
    res = []
    for h in (5,10,20,40):
        G = B[(B["i"] % h == 0) & B["inreg"] & B[f"f{h}"].notna()].copy()
        cmh = B[(B["i"] % h == 0) & B[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cmh)
        G["tot"] = G[f"f{h}"]
        for var in ("forecast","sr"):
            x = G[[var,"ex"]].dropna()
            if len(x) > 10:
                r = stats.spearmanr(x[var], x["ex"])
                sl = stats.linregress(x[var], x["ex"])
                res.append({"h":h,"var":var,"n":len(x),"slope_t":sl.slope/sl.stderr,"spearman":r.correlation,
                            "mean_ex":x["ex"].mean(),"mean_tot":G["tot"].mean()})
    out["grid regressions"] = pd.DataFrame(res)
    # quintiles of swing ratio at 20 grid
    G = B[(B["i"] % 20 == 0) & B["inreg"] & B["f20"].notna()].copy()
    cmh = B[(B["i"] % 20 == 0) & B["f20"].notna()].groupby("coin")["f20"].mean()
    G["ex"] = G["f20"] - G["coin"].map(cmh)
    G = G.dropna(subset=["sr"])
    G["q"] = pd.qcut(G["sr"], 4, labels=False, duplicates="drop")
    out["sr quartile 20d"] = G.groupby("q").agg(n=("ex","size"), sr=("sr","mean"), ex=("ex","mean"), tot=("f20","mean"))
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c in data["trades"] for t in data["trades"][c].values()], ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n":len(T),"sum net":p.sum(),"top5 sum":p.head(5).sum(),"top10 sum":p.head(10).sum(),"win share":(p>0).mean(),"median dur days":T["duration_minutes"].median()/1440})
    return out

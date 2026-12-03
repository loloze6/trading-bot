def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for c in bars:
        allc = []
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].shift(-1)/b["close"]-1
            allc.append(b["ret1"].dropna())
        mu = pd.concat(allc).mean()
        for w, b in bars[c].items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].shift(-1)/b["close"]-1
            b["bk1"] = b["postRebalance_total_value"].shift(-1)  # approximate
            b["bret"] = b["total_portfolio_value"].shift(-1)/b["postRebalance_total_value"]-1
            # book return incl fee of next rebalance: use postRebalance next/ postRebalance now
            b["bret"] = b["postRebalance_total_value"].shift(-1)/b["postRebalance_total_value"]-1
            b["inreg"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            dr = b["close"].pct_change()
            sd30 = dr.rolling(30).std()
            b["z"] = dr/sd30
            b["coin"] = c; b["w"] = w; b["mu"] = mu
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["i"] = np.arange(len(b))
            for h in [1,2,3,5,10]:
                b[f"f{h}"] = b["close"].shift(-h)/b["close"]-1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B.inreg & B.bret.notna()].copy()
    R["drift"] = R.pos*R.mu
    R["mkt"] = R.pos*R.ret1
    R["ts"] = pd.to_datetime(R.timestamp).dt.floor("D")
    day = R.groupby("ts")[["bret","drift","ret1"]].mean()
    out["book_decomp"] = pd.Series({"days": len(day), "book_mean_bps": day.bret.mean()*1e4,
        "drift_part_bps": day.drift.mean()*1e4, "hold_mean_bps": day.ret1.mean()*1e4,
        "book_sharpe": day.bret.mean()/day.bret.std()*np.sqrt(365),
        "hold_sharpe": day.ret1.mean()/day.ret1.std()*np.sqrt(365),
        "t_book": stats.ttest_1samp(day.bret,0).statistic})
    out["by_coin"] = R.groupby("coin").agg(n=("bret","size"), book_bps=("bret", lambda x: x.mean()*1e4),
        hold_bps=("ret1", lambda x: x.mean()*1e4), drift_bps=("drift", lambda x: x.mean()*1e4),
        sum_bret=("bret","sum"), possh=("pos", lambda x:(x>0).mean()))
    out["by_window"] = R.groupby("w").agg(n=("bret","size"), book_sum=("bret","sum"), hold_sum=("ret1","sum"))
    out["by_year"] = R.groupby("year").agg(n=("bret","size"), book_bps=("bret", lambda x: x.mean()*1e4), hold_bps=("ret1", lambda x: x.mean()*1e4))
    # book by today's z bucket (state of entry day)
    R["zb"] = pd.cut(R.z, [-np.inf,-1,0,1,2,np.inf])
    out["book_by_z_today"] = R.groupby("zb", observed=True).agg(n=("bret","size"), book_bps=("bret", lambda x: x.mean()*1e4), ret1_bps=("ret1", lambda x: x.mean()*1e4), pos=("pos","mean"))
    # horizon test: in-regime non-overlapping grids, excess vs z
    res = []
    for h in [1,2,3,5,10]:
        g = B[(B.i % h == 0) & B.inreg & B[f"f{h}"].notna() & B.z.notna()].copy()
        mus = B[(B.i % h ==0) & B[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g.coin.map(mus)
        sl = stats.linregress(g.z, g.ex)
        up = g[g.z>0].ex; dn = g[g.z<=0].ex
        big = g[g.z>1].ex
        res.append({"h":h,"n":len(g),"slope_t":sl.slope/sl.stderr,"ex_up_pct":up.mean()*100,"t_up":stats.ttest_1samp(up,0).statistic,
                    "ex_dn_pct":dn.mean()*100,"t_dn":stats.ttest_1samp(dn,0).statistic,"ex_z>1_pct":big.mean()*100,"n_z>1":len(big),
                    "raw_mean_pct":g[f"f{h}"].mean()*100})
    out["horizon_inregime"] = pd.DataFrame(res)
    res = []
    for h in [1,5,10]:
        g = B[(B.i % h == 0) & ~B.inreg & B[f"f{h}"].notna() & B.z.notna()].copy()
        mus = B[(B.i % h ==0) & B[f"f{h}"].notna()].groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g.coin.map(mus)
        sl = stats.linregress(g.z, g.ex)
        res.append({"h":h,"n":len(g),"slope_t":sl.slope/sl.stderr,"ex_mean_pct":g.ex.mean()*100})
    out["horizon_outregime"] = pd.DataFrame(res)
    T = []
    for c in data["trades"]:
        for w,t in data["trades"][c].items():
            t = t.copy(); t["coin"]=c; T.append(t)
    T = pd.concat(T)
    p = T.net_profit_loss_percent.sort_values(ascending=False)
    out["trades"] = pd.Series({"n":len(p),"sum":p.sum(),"top10_sum":p.head(10).sum(),"top5pct_sum":p.head(max(1,len(p)//20)).sum(),"winrate":(p>0).mean(),"median":p.median(),"mean_days":T.duration_minutes.mean()/1440})
    return out

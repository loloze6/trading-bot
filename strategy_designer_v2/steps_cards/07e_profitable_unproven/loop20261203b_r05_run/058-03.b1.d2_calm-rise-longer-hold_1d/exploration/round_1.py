def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    allmean = {}
    for c, ws in data["bars"].items():
        r = []
        for w, b in ws.items():
            cl = b["close"].values
            r.append(cl[1:]/cl[:-1]-1)
        allmean[c] = np.nanmean(np.concatenate(r))
    for c, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            pv = b["postRebalance_total_value"].values
            nxt = np.r_[cl[1:]/cl[:-1]-1, np.nan]
            bk = np.r_[pv[1:]/pv[:-1]-1, np.nan]
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": c, "win": w, "year": ts.dt.year.values,
                "inreg": ((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values,
                "alloc": b["postRebalance_current_allocation"].values, "fc": b["forecast"].values,
                "nxt": nxt, "bk": bk, "pos": np.arange(len(b))})
            for h in [1,5,10,15,30]:
                f = np.full(len(b), np.nan); f[:-h] = cl[h:]/cl[:-h]-1
                df[f"f{h}"] = f
            df["drift"] = allmean[c]
            rows.append(df)
    d = pd.concat(rows)
    d["ts"] = d.groupby(["coin","win"]).cumcount()
    rg = d[d.inreg & d.bk.notna()].copy()
    rg["market"] = rg.alloc*rg.drift
    rg["timing"] = rg.bk - rg.market
    out["by_coin"] = rg.groupby("coin").agg(days=("bk","size"), book_bps=("bk",lambda x: x.mean()*1e4),
        coin_bps=("nxt",lambda x:x.mean()*1e4), market_bps=("market",lambda x:x.mean()*1e4),
        alloc=("alloc","mean"), sum_book=("bk","sum"))
    out["by_year"] = rg.groupby("year").agg(days=("bk","size"), book_bps=("bk",lambda x:x.mean()*1e4),
        coin_bps=("nxt",lambda x:x.mean()*1e4), market_bps=("market",lambda x:x.mean()*1e4), sum_book=("bk","sum"))
    out["by_window"] = rg.groupby("win").agg(days=("bk","size"), book_bps=("bk",lambda x:x.mean()*1e4),
        coin_bps=("nxt",lambda x:x.mean()*1e4), sum_book=("bk","sum"))
    tot = rg[["bk","market","timing"]].mean()*1e4
    out["overall_bps_book_market_timing"] = tot
    out["coin_drift_alldays_bps"] = pd.Series(allmean)*1e4
    # in-regime vs out-of-regime coin forward returns, non-overlapping grids
    res = {}
    for h in [1,5,10,15,30]:
        g = d[(d.pos % h == 0) & d[f"f{h}"].notna()]
        a = g[g.inreg][f"f{h}"]-g[g.inreg].drift*h; o = g[~g.inreg][f"f{h}"]-g[~g.inreg].drift*h
        res[h] = {"in_mean%": a.mean()*100, "in_n": len(a), "in_t": stats.ttest_1samp(a,0).statistic,
                  "out_mean%": o.mean()*100, "out_n": len(o)}
    out["regime_vs_out_excess"] = pd.DataFrame(res).T
    # forecast terciles within regime, by horizon
    res2 = {}
    for h in [1,5,10,15,30]:
        g = d[(d.pos % h == 0) & d[f"f{h}"].notna() & d.inreg].copy()
        g["ex"] = g[f"f{h}"]-g.drift*h
        g["grp"] = np.where(g.fc<=0,"zero", np.where(g.fc<g.loc[g.fc>0,"fc"].median(),"low","high"))
        m = g.groupby("grp")["ex"].agg(["mean","count"])
        res2[h] = {f"{k}_mean%": m.loc[k,"mean"]*100 for k in m.index}
        res2[h].update({f"{k}_n": m.loc[k,"count"] for k in m.index})
        if (g.fc>0).sum()>5:
            res2[h]["corr_fc_ex"] = np.corrcoef(g.fc, g.ex)[0,1]
    out["fc_groups_by_h"] = pd.DataFrame(res2).T
    # trades concentration
    tr = []
    for c, ws in data["trades"].items():
        for w, t in ws.items():
            tt = t.copy(); tt["coin"]=c; tr.append(tt)
    tr = pd.concat(tr)
    p = tr["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "mean": p.mean(), "median": p.median(), "win_share": (p>0).mean(),
        "top5_sum": p.head(5).sum(), "total_sum": p.sum(), "top10_sum": p.head(10).sum(),
        "mean_days": tr.duration_minutes.mean()/1440})
    return out

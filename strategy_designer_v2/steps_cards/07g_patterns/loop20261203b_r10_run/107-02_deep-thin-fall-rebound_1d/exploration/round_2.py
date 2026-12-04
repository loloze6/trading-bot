def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    recs = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            b["r3"] = c.pct_change(3)
            sd = c.pct_change().rolling(20).std()
            b["r3s"] = b["r3"]/(sd*np.sqrt(3))
            b["vr"] = v.rolling(3).mean()/v.shift(3).rolling(20).mean()
            b["thin"] = (-b["r3s"]).clip(lower=0)/b["vr"]
            for h in (1, 3):
                b["f%d" % h] = c.shift(-h)/c-1
            b["cc"] = (b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            b["coin"]=coin; b["win"]=w; b["pos"]=np.arange(len(b))
            b["alloc"]=b["postRebalance_current_allocation"]
            b["g1"]=b["alloc"]*b["f1"]
            recs.append(b)
    d = pd.concat(recs)
    for h in (1, 3):
        g = d[(d["pos"] % h == 0) & d["f%d" % h].notna()]
        mu = g.groupby("coin")["f%d" % h].mean()
        g = g.assign(ex=g["f%d" % h]-g["coin"].map(mu))
        cc = g[g["cc"]]
        out["h%d_cc_mean_ex" % h] = pd.Series({"n": len(cc), "mean": cc["ex"].mean(),
                    "t": stats.ttest_1samp(cc["ex"],0).statistic})
        f = cc[(cc["r3"]<0)].dropna(subset=["thin","ex"])
        f = f.assign(b=pd.qcut(f["thin"].rank(method="first"),3,labels=False))
        r = f.groupby("b").agg(n=("ex","size"), thin=("thin","mean"), vr=("vr","mean"), ex=("ex","mean"),
                              t=("ex", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))))
        sl = stats.linregress(f["thin"].clip(upper=f["thin"].quantile(.99)), f["ex"])
        r.loc["slope_t"] = [len(f), np.nan, np.nan, sl.slope, sl.slope/sl.stderr]
        out["h%d_falls_by_thin" % h] = r
        # falls light vs heavy volume (vr split at 1)
        f2 = cc[(cc["r3"]<0)].dropna(subset=["vr","ex"])
        lt = f2[f2["vr"]<1]["ex"]; hv = f2[f2["vr"]>=1]["ex"]
        out["h%d_light_vs_heavy" % h] = pd.Series({"n_light": len(lt), "light": lt.mean(),
              "n_heavy": len(hv), "heavy": hv.mean(), "welch_t": stats.ttest_ind(lt, hv, equal_var=False).statistic})
    # book gain by position size on cc bars
    a = d[d["cc"] & d["g1"].notna()]
    out["book_bar_gain"] = pd.Series({"bars": len(a), "in_pos": (a["alloc"]>0).mean(),
            "mean_gain_bps": a["g1"].mean()*1e4, "mean_alloc": a["alloc"].mean(),
            "coin_ret_bps_inpos": a.loc[a["alloc"]>0,"f1"].mean()*1e4,
            "coin_ret_bps_flat": a.loc[a["alloc"]<=0,"f1"].mean()*1e4})
    tr = []
    for coin, ws in data["trades"].items():
        for w, t in ws.items():
            tr.append(t.assign(coin=coin))
    tr = pd.concat(tr)
    out["trades"] = tr.groupby("coin")["net_profit_loss_percent"].agg(["count","mean","median"])
    return out

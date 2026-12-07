def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # ---------- book on regime days ----------
    rows = []
    for c, ws in bars.items():
        allret = []
        for w, b in ws.items():
            b = b.copy()
            r = b["close"].pct_change().shift(-1)
            allret.append(r.dropna())
        mu = pd.concat(allret).mean() if allret else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            v = b["postRebalance_total_value"]
            b["book_next"] = v.shift(-1)/v - 1  # approx day return carried from this close
            b["coin_next"] = b["close"].shift(-1)/b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["inreg"] = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="agitated")
            b["coin"] = c; b["win"] = w; b["mu"] = mu
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B["inreg"] & B["book_next"].notna()].copy()
    R["drift_part"] = R["pos"]*R["mu"]
    R["timing_part"] = R["pos"]*(R["coin_next"]-R["mu"])
    daily = R.groupby("timestamp")[["book_next","drift_part","timing_part","coin_next"]].mean()
    out["book_regime_days"] = pd.Series({
        "days": len(daily), "mean_bps": daily.book_next.mean()*1e4,
        "t": daily.book_next.mean()/daily.book_next.std()*np.sqrt(len(daily)),
        "drift_part_bps": daily.drift_part.mean()*1e4, "timing_part_bps": daily.timing_part.mean()*1e4,
        "timing_t": daily.timing_part.mean()/daily.timing_part.std()*np.sqrt(len(daily)),
        "hold_mean_bps": daily.coin_next.mean()*1e4, "mean_pos": R["pos"].mean()})
    out["by_coin"] = R.groupby("coin").agg(n=("book_next","size"), sum_book=("book_next","sum"),
        drift=("drift_part","sum"), timing=("timing_part","sum"), pos=("pos","mean"), coin_mean_bps=("coin_next", lambda x: x.mean()*1e4))
    out["by_window"] = R.groupby("win").agg(n=("book_next","size"), sum_book=("book_next","sum"),
        timing=("timing_part","sum"), coin_sum=("coin_next","sum"))
    out["by_year"] = R.groupby("year").agg(n=("book_next","size"), sum_book=("book_next","sum"), timing=("timing_part","sum"))
    # ---------- trades concentration ----------
    T = []
    for c, ws in data["trades"].items():
        for w, t in ws.items():
            if len(t): T.append(t.assign(coin=c, win=w))
    T = pd.concat(T, ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top5": p.head(5).sum(), "top10": p.head(10).sum(),
        "win_share": (p>0).mean(), "median": p.median(), "mean_dur_days": T["duration_minutes"].mean()/1440})
    # ---------- signal vs horizons, regime bars, up3 and down3 ----------
    res = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            hi = b["high"].rolling(3).max(); lo = b["low"].rolling(3).min()
            rng = (b["high"]-b["low"]).rolling(20).mean()
            st = (hi-lo)/rng
            r3 = b["close"]/b["close"].shift(3)-1
            r1 = b["close"].pct_change()
            d1 = (b["high"]-b["low"])/rng
            clpos = (b["close"]-lo)/(hi-lo)
            inreg = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            for h in [1,3,5,10,20]:
                fwd = b["close"].shift(-h)/b["close"]-1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"st":st, "r3":r3, "r1":r1, "d1":d1, "clpos":clpos, "fwd":fwd, "inreg":inreg, "fc":b["forecast"]}).iloc[idx]
                d["coin"]=c; d["h"]=h; d["win"]=w
                res.append(d)
    D = pd.concat(res, ignore_index=True)
    # coin holding means per horizon (all bars grid)
    D["hold"] = D.groupby(["coin","h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"]-D["hold"]
    D = D.dropna(subset=["st","fwd","r3"])
    rr = []
    for h in [1,3,5,10,20]:
        for lab, m in [("up3", (D.r3>0)), ("down3", (D.r3<=0)), ("all", D.r3==D.r3)]:
            s = D[(D.h==h)&D.inreg&m]
            if len(s) > 20:
                lr = stats.linregress(s.st, s.ex)
                rr.append({"h":h, "grp":lab, "n":len(s), "slope":lr.slope, "t":lr.slope/lr.stderr,
                           "mean_ex":s.ex.mean(), "t_mean":s.ex.mean()/s.ex.std()*np.sqrt(len(s)),
                           "mean_fwd":s.fwd.mean()})
    out["horizon_slopes_regime"] = pd.DataFrame(rr)
    # quintiles of stretch at h=5, in regime
    s = D[(D.h==5)&D.inreg].copy()
    s["q"] = pd.qcut(s.st, 5, labels=False)
    out["q_stretch_h5_up3"] = s[s.r3>0].groupby("q").agg(n=("ex","size"), st=("st","mean"), ex=("ex","mean"), fwd=("fwd","mean"))
    out["q_stretch_h5_down3"] = s[s.r3<=0].groupby("q").agg(n=("ex","size"), ex=("ex","mean"), fwd=("fwd","mean"))
    # other predictors on regime grid h=5 and h=10
    pr = []
    for h in [5,10]:
        s = D[(D.h==h)&D.inreg].dropna(subset=["r1","d1","clpos"])
        for v in ["st","r3","r1","d1","clpos"]:
            lr = stats.linregress(s[v], s.ex)
            pr.append({"h":h,"var":v,"n":len(s),"t":lr.slope/lr.stderr,"corr":lr.rvalue})
    out["predictors_regime"] = pd.DataFrame(pr)
    # outside regime: same slope
    rr2=[]
    for h in [5,10]:
        s = D[(D.h==h)&(~D.inreg)&(D.r3>0)]
        lr = stats.linregress(s.st, s.ex)
        rr2.append({"h":h,"n":len(s),"t":lr.slope/lr.stderr,"mean_ex":s.ex.mean()})
    out["outside_regime_up3"] = pd.DataFrame(rr2)
    return out

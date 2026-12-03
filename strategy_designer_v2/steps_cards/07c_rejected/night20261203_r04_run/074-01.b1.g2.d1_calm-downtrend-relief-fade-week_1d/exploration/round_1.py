def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            r = np.r_[np.nan, c[1:] / c[:-1] - 1]
            absr = pd.Series(np.abs(r)).rolling(30, min_periods=20).mean().values
            # run length of down closes ending at t-1, and loss
            runlen = np.zeros(n); runloss = np.zeros(n)
            k = 0
            for t in range(1, n):
                if r[t] < 0: k += 1
                else: k = 0
                runlen[t] = k
            for t in range(n):
                rl_prev = runlen[t-1] if t >= 1 else 0
                ev = (t >= 1) and r[t] > 0 and rl_prev > 0
                depth = np.nan
                if ev:
                    L = int(rl_prev)
                    if t - 1 - L >= 0:
                        depth = (1 - c[t-1] / c[t-1-L]) / absr[t] if absr[t] > 0 else np.nan
                fw = {}
                for h in (1, 2, 3, 5, 10):
                    fw[h] = c[t+h] / c[t] - 1 if t + h < n else np.nan
                rows.append(dict(coin=coin, w=w, pos=t, year=pd.Timestamp(b["timestamp"].iloc[t]).year,
                                 trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t],
                                 ev=ev, runlen=rl_prev if ev else 0, depth=depth, r0=r[t],
                                 **{f"f{h}": fw[h] for h in fw}))
    d = pd.DataFrame(rows)
    fc = d[(d.trend == "falling") & (d.agit == "calm")]
    out = {}
    # mean fwd returns, events vs non-events in falling calm (short sign = -ret)
    res = []
    for h in (1, 2, 3, 5, 10):
        g = fc[fc.pos % h == 0] if h > 1 else fc
        e = g[g.ev][f"f{h}"].dropna(); o = g[~g.ev][f"f{h}"].dropna()
        allfc = g[f"f{h}"].dropna()
        t1 = stats.ttest_1samp(e, 0).statistic
        tw = stats.ttest_ind(e, o, equal_var=False).statistic
        res.append(dict(h=h, n_ev=len(e), ev_mean=e.mean(), t_ev=t1, other_mean=o.mean(), n_other=len(o), t_diff=tw, allfc_mean=allfc.mean()))
    out["fc_events_vs_other"] = pd.DataFrame(res)
    # by run length (1-day forward and 5-day), every event (overlap ok for h1)
    e = fc[fc.ev].copy()
    e["rl"] = e.runlen.clip(upper=5)
    out["fc_by_runlen"] = e.groupby("rl").agg(n=("f1", "size"), f1=("f1", "mean"), f3=("f3", "mean"), f5=("f5", "mean"), r0=("r0", "mean"))
    e["dq"] = pd.qcut(e.depth, 4, labels=False, duplicates="drop")
    out["fc_by_depth_q"] = e.groupby("dq").agg(n=("f1", "size"), depth=("depth", "mean"), f1=("f1", "mean"), f2=("f2", "mean"), f5=("f5", "mean"), f10=("f10", "mean"))
    e["r0q"] = pd.qcut(e.r0, 4, labels=False, duplicates="drop")
    out["fc_by_upday_size_q"] = e.groupby("r0q").agg(n=("f1", "size"), r0=("r0", "mean"), f1=("f1", "mean"), f2=("f2", "mean"), f5=("f5", "mean"))
    out["fc_by_coin"] = e.groupby("coin").agg(n=("f1", "size"), f1=("f1", "mean"), f5=("f5", "mean"))
    out["fc_by_year"] = e.groupby("year").agg(n=("f1", "size"), f1=("f1", "mean"), f5=("f5", "mean"))
    # other regimes, events forward 1d and 5d
    d["reg"] = d.trend + "_" + d.agit
    ev = d[d.ev]
    out["events_by_regime"] = ev.groupby("reg").agg(n=("f1", "size"), f1=("f1", "mean"), f5=("f5", "mean"))
    out["all_by_regime"] = d.groupby("reg").agg(n=("f1", "size"), f1=("f1", "mean"), f5=("f5", "mean"))
    # in falling calm: after down day (continuation) vs up day
    fc2 = fc.copy(); fc2["upday"] = fc2.r0 > 0
    fc2["r0q"] = pd.qcut(fc2.r0, 5, labels=False, duplicates="drop")
    out["fc_all_by_day_ret_q"] = fc2.groupby("r0q").agg(n=("f1", "size"), r0=("r0", "mean"), f1=("f1", "mean"), f5=("f5", "mean"))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    # coin-level mean daily return over all windows (holding)
    coin_mean = {}
    for c in bars:
        rr = []
        for w, b in bars[c].items():
            r = b["close"].pct_change()
            rr.append(r.dropna())
        coin_mean[c] = pd.concat(rr).mean()
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            nxt = b["close"].shift(-1) / b["close"] - 1
            pos = b["postRebalance_current_allocation"]
            bv = b["postRebalance_total_value"]
            bret_next = bv.shift(-1) / bv - 1
            yr = pd.to_datetime(b["timestamp"]).dt.year
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            f = b["forecast"]
            for h in [1, 3, 5, 10, 20]:
                b[f"fwd{h}"] = b["close"].shift(-h) / b["close"] - 1
            df = pd.DataFrame({"coin": c, "w": w, "year": yr, "rc": rc, "pos": pos,
                               "nxt": nxt, "bret": bret_next, "f": f,
                               "i": np.arange(len(b)),
                               "trend": b["regime_trend"], "ag": b["regime_agitation"],
                               "r1": b["close"].pct_change()})
            for h in [1, 3, 5, 10, 20]:
                df[f"fwd{h}"] = b[f"fwd{h}"]
            df["cm"] = coin_mean[c]
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    rcd = d[d.rc & d.bret.notna()]
    # book days: mean over coins per timestamp-ish: use (w,i) not available across coins; group by year+coin approximations
    out["n coin-days rc"] = len(rcd)
    out["mean book ret per coin-day rc (bps)"] = rcd.bret.mean() * 1e4
    out["mean pos rc"] = rcd.pos.mean()
    out["mean coin nxt ret rc (bps)"] = rcd.nxt.mean() * 1e4
    out["mean coin ret all days (bps)"] = d.nxt.mean() * 1e4
    out["market part pos*cm (bps)"] = (rcd.pos * rcd.cm).mean() * 1e4
    out["pos*nxt rc (bps)"] = (rcd.pos * rcd.nxt).mean() * 1e4
    # position on f>0 vs f==0 days
    g = rcd.assign(fpos=rcd.f > 0).groupby("fpos").agg(n=("nxt", "size"), pos=("pos", "mean"),
        nxt_bps=("nxt", lambda x: x.mean() * 1e4), bret_bps=("bret", lambda x: x.mean() * 1e4))
    out["by forecast>0 today"] = g
    pc = rcd.groupby("coin").agg(n=("bret", "size"), bret_bps=("bret", lambda x: x.mean() * 1e4),
        nxt_bps=("nxt", lambda x: x.mean() * 1e4), cm_bps=("cm", lambda x: x.mean() * 1e4),
        sum_bret=("bret", "sum"))
    out["per coin"] = pc
    py = rcd.groupby("year").agg(n=("bret", "size"), bret_bps=("bret", lambda x: x.mean() * 1e4),
        nxt_bps=("nxt", lambda x: x.mean() * 1e4), sum_bret=("bret", "sum"))
    out["per year"] = py
    # regime drift: coin next-day return by regime, all coins
    out["nxt by regime (bps)"] = d.groupby(["trend", "ag"]).nxt.agg(["size", lambda x: x.mean() * 1e4])
    # forecast vs forward returns at horizons, rc bars, grid sampling, and also r1/std buckets
    res = []
    for h in [1, 3, 5, 10, 20]:
        s = d[d.rc & (d.i % h == 0) & d[f"fwd{h}"].notna()]
        x = s.f; y = s[f"fwd{h}"]
        sl = stats.linregress(x, y)
        up = s[s.f > 0][f"fwd{h}"]; z = s[s.f <= 0][f"fwd{h}"]
        t = stats.ttest_ind(up, z, equal_var=False)
        res.append({"h": h, "n": len(s), "slope_t": sl.slope / sl.stderr, "up_mean%": up.mean() * 100,
                    "flat_mean%": z.mean() * 100, "welch_t": t.statistic, "n_up": len(up)})
    out["forecast vs fwd, rc grid"] = pd.DataFrame(res)
    # r1 sign buckets in rc (any day): all-sign continuation
    res = []
    for h in [3, 5, 10, 20]:
        s = d[d.rc & (d.i % h == 0) & d[f"fwd{h}"].notna() & d.r1.notna()].copy()
        s["q"] = pd.qcut(s.r1, 5, labels=False)
        gg = s.groupby("q")[f"fwd{h}"].agg(["size", "mean"])
        gg["mean"] *= 100
        gg["h"] = h
        res.append(gg.reset_index())
    out["r1 quintile fwd% rc"] = pd.concat(res)
    return out

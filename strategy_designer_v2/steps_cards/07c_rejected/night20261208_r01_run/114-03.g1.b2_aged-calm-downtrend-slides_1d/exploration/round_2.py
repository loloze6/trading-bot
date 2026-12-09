def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            tr = b["regime_trend"].astype(str).values
            ag = b["regime_agitation"].astype(str).values
            fc = pd.to_numeric(b["forecast"], errors="coerce").values
            n = len(b)
            run = np.zeros(n); cens = np.zeros(n, dtype=bool)
            for i in range(n):
                if tr[i] == "falling":
                    if i > 0 and tr[i-1] == "falling":
                        run[i] = run[i-1] + 1; cens[i] = cens[i-1]
                    else:
                        run[i] = 1; cens[i] = (i == 0)
            r10 = np.full(n, np.nan); r10[10:] = c[10:] / c[:-10] - 1
            r3 = np.full(n, np.nan); r3[3:] = c[3:] / c[:-3] - 1
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, trend=tr[i], ag=ag[i], run=run[i], cens=cens[i],
                                     fc=fc[i], fwd=c[i+h]/c[i]-1, r3=r3[i], r10=r10[i], yr=yr[i]))
    df = pd.DataFrame(rows)
    df["mu"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["mu"]
    def agg(g):
        r = g["ex"].agg(["count", "mean", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        return r.round(4)
    out["ex_by_regime_h10"] = agg(df[df.h == 10].groupby(["trend", "ag"]))
    out["ex_by_regime_h20"] = agg(df[df.h == 20].groupby(["trend", "ag"]))
    f = df[df.trend == "falling"].copy()
    f["age"] = f.run + 20
    f["agebin"] = pd.cut(f.age, [0, 35, 50, 70, 100, 10000])
    out["falling_uncens_age_ag_h"] = agg(f[~f.cens].groupby(["h", "ag", "agebin"]))
    out["falling_cens_ag_h"] = agg(f[f.cens].groupby(["h", "ag"]))
    res = []
    for h in (5, 10, 20):
        for a in ("calm", "agitated", "all"):
            for nm, s in (("uncens", f[~f.cens]), ("fc", f[f.fc.abs() > 0])):
                s = s[(s.h == h) & ((s.ag == a) | (a == "all"))]
                x = s.age if nm == "uncens" else s.fc.abs()
                if len(s) > 15:
                    sl = stats.linregress(x, s.ex)
                    res.append(dict(h=h, ag=a, x=nm, n=len(s), slope=sl.slope, t=sl.slope / sl.stderr))
    out["slope_ex_on_age"] = pd.DataFrame(res).round(5)
    fc_ = f[(f.ag == "calm") & f.r10.notna()]
    res = []
    for h in (5, 10, 20):
        s = fc_[fc_.h == h]
        sl = stats.linregress(s.r10, s.ex)
        res.append(dict(h=h, n=len(s), slope=sl.slope, t=sl.slope / sl.stderr))
        s2 = s[s.r3.notna()]; sl = stats.linregress(s2.r3, s2.ex)
        res.append(dict(h=-h, n=len(s2), slope=sl.slope, t=sl.slope / sl.stderr))
    out["fallcalm_past_ret_slope (neg h = r3)"] = pd.DataFrame(res).round(4)
    fcal = f[(f.ag == "calm") & (f.h == 10)]
    out["fallcalm_h10_by_coin"] = agg(fcal.groupby("coin"))
    out["fallcalm_h10_by_year"] = agg(fcal.groupby("yr"))
    q = fcal[fcal.r10.notna()].copy(); q["r10q"] = pd.qcut(q.r10, 4, labels=False)
    out["fallcalm_h10_by_past10d_quartile"] = agg(q.groupby("r10q"))
    out["fallcalm_r10_q_edges"] = q.groupby("r10q")["r10"].agg(["min", "max"]).round(3)
    return out

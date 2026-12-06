def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            hh = h.rolling(20, min_periods=20).max(); ll = l.rolling(20, min_periods=20).min()
            pos = (c - ll) / (hh - ll)
            ret20 = c / c.shift(20) - 1
            rng = (h - l) / c
            usual = rng.rolling(60, min_periods=20).median()
            wide = rng / usual
            dayret = c / c.shift(1) - 1
            cc = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")).values
            for H in [3, 5, 10]:
                fwd = c.shift(-H) / c - 1
                for off in range(H):
                    for i in range(off, len(b), H):
                        if pd.isna(fwd.iloc[i]):
                            continue
                        rows.append(dict(coin=coin, w=w, H=H, off=off, fwd=fwd.iloc[i], pos=pos.iloc[i],
                                         ret20=ret20.iloc[i], wide=wide.iloc[i], dayret=dayret.iloc[i], cc=cc[i],
                                         year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    base = df[df.off == 0]
    m = base.groupby(["coin", "H"])["fwd"].mean().rename("mu")
    df = df.join(m, on=["coin", "H"])
    df["ex"] = df["fwd"] - df["mu"]
    cc = df[df.cc]
    def sl(d, x, y="ex"):
        d = d.dropna(subset=[x, y])
        if len(d) < 8: return (np.nan, len(d))
        r = stats.linregress(d[x], d[y]); return (r.slope / r.stderr, len(d))
    res = []
    for H in [3, 5, 10]:
        for off in range(H):
            d = cc[(cc.H == H) & (cc.off == off)]
            tp, n = sl(d, "pos"); tw, _ = sl(d, "wide"); tr, _ = sl(d, "ret20")
            dn = d[d.ret20 <= 0]; twn, nn = sl(dn, "wide")
            dp = d[d.ret20 > 0]; tpp, npp = sl(dp, "pos")
            res.append(dict(H=H, off=off, n=n, t_pos=tp, t_wide=tw, t_ret20=tr, t_wide_r20neg=twn, n_r20neg=nn, t_pos_r20pos=tpp, n_r20pos=npp))
    out["t by grid offset"] = pd.DataFrame(res)
    d5 = cc[(cc.H == 5) & (cc.off == 0)].dropna(subset=["pos"]).copy()
    d5["posq"] = pd.qcut(d5["pos"], 4, labels=False, duplicates="drop")
    out["H5 by pos quartile (off0)"] = d5.groupby("posq").agg(ex=("ex", "mean"), fwd=("fwd", "mean"), n=("ex", "size"), pos=("pos", "mean"))
    out["H5 pos slope t by coin (off0)"] = pd.Series({k: sl(g, "pos")[0] for k, g in d5.groupby("coin")})
    out["H5 pos slope t by year (off0)"] = pd.Series({k: sl(g, "pos")[0] for k, g in d5.groupby("year")})
    d5w = cc[(cc.H == 5) & (cc.off == 0)].dropna(subset=["wide", "dayret"]).copy()
    d5w["dsign"] = np.where(d5w.dayret > 0, "up day", "down day")
    out["H5 wide slope t by day sign"] = pd.Series({k: sl(g, "wide")[0] for k, g in d5w.groupby("dsign")})
    d5w["wq"] = pd.qcut(d5w["wide"], 3, labels=False, duplicates="drop")
    out["H5 by wide tercile"] = d5w.groupby("wq").agg(ex=("ex", "mean"), fwd=("fwd", "mean"), n=("ex", "size"), wide=("wide", "mean"))
    out["H5 pos slope t outside cc (off0)"] = sl(df[(~df.cc) & (df.H == 5) & (df.off == 0)], "pos")[0]
    return out

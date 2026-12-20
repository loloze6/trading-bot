def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    rec = []
    for coin, wins in data["bars"].items():
        allr = pd.concat([b["close"].pct_change() for b in wins.values()])
        mu1 = allr.mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            ac = r.rolling(61, min_periods=61).apply(lambda x: np.corrcoef(x[:-1], x[1:])[0, 1], raw=True)
            ac30 = r.rolling(31, min_periods=31).apply(lambda x: np.corrcoef(x[:-1], x[1:])[0, 1], raw=True)
            sd = r.rolling(60, min_periods=20).std()
            z = r / sd
            fwd = c.shift(-1) / c - 1
            pos = b["postRebalance_current_allocation"]
            fc = b["forecast"]
            inreg = b["regime"] == "mean_reversion"
            rec.append(dict(coin=coin, w=w, n=len(b), inreg=inreg.mean(),
                            pos_nonzero=(pos != 0).mean(),
                            fc_opposes_lastday=(np.sign(fc[(fc != 0) & (r != 0)]) == -np.sign(r[(fc != 0) & (r != 0)])).mean(),
                            ac_avail=ac.notna().mean(), ac_pos_share=(ac > 0).mean()))
            for i in range(len(b)):
                if pd.isna(fwd.iloc[i]) or pd.isna(z.iloc[i]) or z.iloc[i] == 0:
                    continue
                rows.append(dict(coin=coin, w=w, ac=ac.iloc[i], ac30=ac30.iloc[i], z=z.iloc[i],
                                 nxt=fwd.iloc[i] - mu1, inreg=bool(inreg.iloc[i]), pos=pos.iloc[i],
                                 tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 ts=b["timestamp"].iloc[i]))
    d = pd.DataFrame(rows)
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["fade"] = -np.sign(d["z"]) * d["nxt"]

    def tday(g, col="fade"):
        s = g.groupby("day")[col].sum()
        n = len(g)
        m = g[col].mean()
        se = np.sqrt(len(s)) * s.std() / n if len(s) > 2 else np.nan
        return pd.Series(dict(n=n, days=len(s), mean_bps=m * 1e4, t=m / se))

    out = {}
    rr = pd.DataFrame(rec)
    out["record_overall"] = rr[["inreg", "pos_nonzero", "fc_opposes_lastday", "ac_avail", "ac_pos_share"]].mean()
    out["book_pos_gain_inreg"] = tday(d[d.inreg & (d.pos != 0)].assign(g=lambda x: x.pos * x.nxt), "g")
    a = d[d.ac.notna()].copy()
    a["acq"] = pd.qcut(a["ac"], 5, labels=False)
    out["fade_by_ac60_quintile"] = a.groupby("acq").apply(lambda g: pd.concat([tday(g), pd.Series(dict(ac=g.ac.mean()))]))
    b30 = d[d.ac30.notna()].copy()
    b30["acq"] = pd.qcut(b30["ac30"], 5, labels=False)
    out["fade_by_ac30_quintile"] = b30.groupby("acq").apply(lambda g: pd.concat([tday(g), pd.Series(dict(ac=g.ac30.mean()))]))
    p = a[a.ac > 0].copy()
    p["zq"] = pd.cut(p["z"].abs(), [0, 0.5, 1, 1.5, 2, 100])
    out["acpos_fade_by_absz"] = p.groupby("zq").apply(tday)
    p["side"] = np.where(p.z > 0, "up_day_short", "down_day_long")
    out["acpos_by_side"] = p.groupby("side").apply(tday)
    out["acpos_by_trend"] = p.groupby("tr").apply(tday)
    out["acpos_by_agit"] = p.groupby("ag").apply(tday)
    out["acpos_by_window"] = p.groupby("w").apply(tday)
    # graded: fade gain on ac*|z| within ac>0 ; and full sample next on ac*z
    p["g"] = p["ac"] * p["z"].abs()
    sl = stats.linregress(p["g"], p["fade"])
    out["acpos_fade_on_ac_x_absz"] = pd.Series(dict(slope=sl.slope, t=sl.slope / sl.stderr, n=len(p)))
    q = a[a.ac <= 0].copy()
    out["acneg_fade"] = tday(q)
    out["acneg_by_absz"] = q.assign(zq=pd.cut(q["z"].abs(), [0, 0.5, 1, 1.5, 2, 100])).groupby("zq").apply(tday)
    return out

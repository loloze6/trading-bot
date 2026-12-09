def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            r1 = np.r_[np.nan, c[1:]/c[:-1]-1]
            for H in (7, 14, 28):
                for t in range(0, n, H):
                    if t+H >= n or t < 28: continue
                    past = r1[t-27:t+1]
                    if np.isnan(past).any(): continue
                    p28 = c[t]/c[t-28]-1
                    p7 = c[t]/c[t-7]-1
                    p1 = r1[t]
                    neg = -past[past<0]; pos = past[past>0]
                    ls = 1 - np.sort(neg)[::-1][:3].sum()/neg.sum() if neg.sum()>0 else np.nan
                    gs = 1 - np.sort(pos)[::-1][:3].sum()/pos.sum() if pos.sum()>0 else np.nan
                    eff = abs(p28)/np.abs(past).sum() if np.abs(past).sum()>0 else np.nan
                    vol28 = np.std(past)
                    rows.append(dict(coin=coin, w=w, H=H, t=t, p28=p28, p7=p7, p1=p1, ls=ls, gs=gs, eff=eff,
                                     vol=vol28, fc=b["forecast"].iloc[t],
                                     trend=b["regime_trend"].iloc[t], ag=b["regime_agitation"].iloc[t],
                                     wd=pd.Timestamp(b["timestamp"].iloc[t]).weekday(),
                                     yr=pd.Timestamp(b["timestamp"].iloc[t]).year,
                                     date=str(pd.Timestamp(b["timestamp"].iloc[t]).date()),
                                     fwd=c[t+H]/c[t]-1))
    df = pd.DataFrame(rows)
    # excess over coin mean per H
    df["mu"] = df.groupby(["coin","H"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["mu"]
    def tday(s, d):
        g = s.groupby(d).sum()
        cnt = len(s)
        return s.mean(), s.mean()/ (g.std(ddof=1)*np.sqrt(len(g))/cnt) if len(g)>2 else np.nan, cnt, len(g)
    def summ(sub, by):
        res = []
        for k, g in sub.groupby(by, observed=True):
            m, t, n, nd = tday(g["ex"], g["date"])
            res.append(dict(group=str(k), mean_ex=round(m*100,2), t=round(t,2), n=n, days=nd))
        return pd.DataFrame(res)
    for H in (7, 14, 28):
        s = df[df.H==H].copy()
        s["p28q"] = pd.qcut(s["p28"], 5, labels=False)
        out[f"H{H} by past28 quintile"] = summ(s, "p28q")
        s["effq"] = pd.qcut(s["eff"], 4, labels=False)
        out[f"H{H} by efficiency quartile x sign"] = summ(s, [np.sign(s["p28"]), "effq"])
        s["regime"] = s["trend"]+"_"+s["ag"]
        out[f"H{H} by regime"] = summ(s, "regime")
        s["volq"] = pd.qcut(s["vol"], 4, labels=False)
        out[f"H{H} by vol quartile"] = summ(s, "volq")
    s = df[df.H==7].copy()
    s["p1q"] = pd.qcut(s["p1"], 5, labels=False)
    out["H7 by last-day return quintile"] = summ(s, "p1q")
    s["p7q"] = pd.qcut(s["p7"], 5, labels=False)
    out["H7 by 7d return quintile"] = summ(s, "p7q")
    s28 = df[df.H==28].copy()
    s28["regime"] = s28["trend"]+"_"+s28["ag"]
    s28["p28q"] = pd.qcut(s28["p28"], 3, labels=False)
    out["H28 regime x past28 tercile"] = summ(s28, ["regime","p28q"])
    s14 = df[df.H==14].copy()
    s14["regime"] = s14["trend"]+"_"+s14["ag"]
    s14["p28q"] = pd.qcut(s14["p28"], 3, labels=False)
    out["H14 regime x past28 tercile"] = summ(s14, ["regime","p28q"])
    # rises smoothness
    up = s28[s28.p28>0].copy(); up["gsq"] = pd.qcut(up["gs"], 3, labels=False)
    out["H28 rises by gain-share tercile"] = summ(up, "gsq")
    dn = s28[s28.p28<0].copy(); dn["lsq"] = pd.qcut(dn["ls"], 3, labels=False)
    out["H28 falls by loss-share tercile"] = summ(dn, "lsq")
    # book daily by weekday and year
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"]=coin; d["w"]=w; dd.append(d)
    dd = pd.concat(dd)
    dd["day"] = pd.to_datetime(dd["day"])
    bk = dd.groupby("day")[["book_return","coin_return"]].mean().dropna()
    bk["yr"] = bk.index.year
    out["book by year"] = bk.groupby("yr").agg(book_bps=("book_return", lambda x: x.mean()*1e4),
                                              hold_bps=("coin_return", lambda x: x.mean()*1e4), n=("book_return","size"))
    return out

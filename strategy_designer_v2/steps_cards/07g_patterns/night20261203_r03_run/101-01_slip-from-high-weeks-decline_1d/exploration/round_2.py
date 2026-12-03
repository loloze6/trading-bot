def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            v90 = r1.rolling(90, min_periods=40).std()
            feats = {}
            for k in (10, 20, 30):
                feats[f"vr{k}"] = r1.rolling(k, min_periods=int(k*0.7)).std() / v90
            vol30 = r1.rolling(30, min_periods=20).std()
            feats["slip"] = (c / c.rolling(20, min_periods=10).max() - 1) / vol30
            feats["dvol"] = vol30 / vol30.shift(20) - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            day = pd.to_datetime(b["timestamp"]).dt.date.astype(str)
            n = len(b)
            for h in (10, 20):
                fwd = c.shift(-h) / c - 1
                for off in range(0, h, 5 if h == 20 else 5):
                    for i in range(off, n - h, h):
                        d = dict(coin=coin, w=w, h=h, off=off, rc=rc[i], fwd=fwd[i], yr=yr[i], day=day[i])
                        for f, s in feats.items():
                            d[f] = s[i]
                        rows.append(d)
    df = pd.DataFrame(rows)
    base = df[df.off == 0]
    drift = base.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    rcd = df[df.rc].dropna(subset=["ex"])
    out = {}
    def clt(t, f):
        t = t.dropna(subset=[f])
        x = t[f] - t[f].mean(); y = t["ex"]
        b = (x * y).sum() / (x * x).sum()
        e = y - y.mean() - b * x
        g = (x * e).groupby(t["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / (x * x).sum()
        return b, b / se, len(t), t["day"].nunique()
    res = []
    for h in (10, 20):
        for off in sorted(rcd[rcd.h == h].off.unique()):
            s = rcd[(rcd.h == h) & (rcd.off == off)]
            for f in ["vr10", "vr20", "vr30", "slip", "dvol"]:
                b, t, n, nd = clt(s, f)
                rho = stats.spearmanr(s.dropna(subset=[f])[f], s.dropna(subset=[f])["ex"])[0]
                res.append(dict(h=h, off=off, f=f, slope=round(b, 4), t=round(t, 2), rho=round(rho, 3), n=n, days=nd))
    out["robust_offsets"] = pd.DataFrame(res)
    s = rcd[(rcd.h == 20)].dropna(subset=["vr30"])
    s = s.assign(q=pd.qcut(s.vr30, 4, labels=False))
    out["vr30_quart_h20_alloffsets"] = s.groupby("q").agg(vr=("vr30", "mean"), ex=("ex", "mean"), fwd=("fwd", "mean"), n=("ex", "size"))
    s10 = rcd[(rcd.h == 10)].dropna(subset=["vr30"])
    s10 = s10.assign(hi=s10.vr30 > s10.vr30.median())
    out["vr30_by_coin_h10"] = s10.groupby(["coin", "hi"])["ex"].mean().unstack()
    out["vr30_by_year_h10"] = s10.groupby(["yr", "hi"])["ex"].mean().unstack()
    out["vr30_by_window_sign_h10"] = s10.groupby(["w", "hi"])["ex"].mean().unstack().assign(d=lambda x: x[True] - x[False])["d"].describe()
    out["corr_vr30_slip"] = rcd[rcd.h == 20][["vr30", "slip", "dvol"]].corr()
    return out

def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; o = b["open"]; hi = b["high"]; lo = b["low"]
            rr = (hi - lo) / c
            wid = rr.rolling(10).mean() / rr.rolling(90, min_periods=60).mean() - 1
            body = ((c - o) / (hi - lo).replace(0, np.nan))
            # range-weighted close direction of last 10 days: + wide bars closed up, - closed down
            wdir = (body * rr).rolling(10).sum() / rr.rolling(10).sum()
            past = c / c.shift(10) - 1
            n = len(b)
            for h in (5, 10, 20):
                for off in range(0, h):
                    for i in range(off, n - h, h):
                        rows.append(dict(coin=coin, win=w, h=h, off=off, i=i,
                            day=str(b["timestamp"].iloc[i])[:10],
                            reg=f'{b["regime_trend"].iloc[i]}_{b["regime_agitation"].iloc[i]}',
                            fc=b["forecast"].iloc[i], wid=wid.iloc[i], wdir=wdir.iloc[i], past=past.iloc[i],
                            fwd=c.iloc[i + h] / c.iloc[i] - 1))
    d = pd.DataFrame(rows)
    drift = d[d.off == 0].groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(drift, on=["coin", "h"])
    d["ex"] = d["fwd"] - d["drift"]
    out = {}
    cc = d[(d.reg == "choppy_calm") & d.wid.notna()].copy()
    def summ(g):
        dd = g.groupby("day")["ex"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(dd), mean_ex=g["ex"].mean(), median_fwd=g["fwd"].median(), t=t))
    # all offsets pooled: correlation of widening with excess per horizon (mean over offsets)
    res = []
    for h in (5, 10, 20):
        g = cc[cc.h == h]
        rs = g.groupby("off").apply(lambda x: x.wid.corr(x.ex))
        rd = g.groupby("off").apply(lambda x: (x.wid * x.wdir).corr(x.ex))
        res.append(dict(h=h, cases_per_off=len(g) / h, mean_r_wid=rs.mean(), share_neg_r=(rs < 0).mean(),
                        mean_r_wid_x_dir=rd.mean(), share_pos_r_dir=(rd > 0).mean()))
    out["choppy calm: corr widening vs excess, mean over grid offsets"] = pd.DataFrame(res).set_index("h")
    for h in (10, 20):
        g = cc[(cc.h == h) & (cc.off == 0)].copy()
        g["wq"] = pd.qcut(g.wid.rank(method="first"), 3, labels=["lo", "mid", "hi"])
        g["dirq"] = np.where(g.wdir < 0, "wide_bars_closed_down", "wide_bars_closed_up")
        out[f"choppy calm h{h} off0 by widening tercile"] = g.groupby("wq").apply(summ)
        out[f"choppy calm h{h} off0 widened only by close direction"] = g[g.wid > 0].groupby("dirq").apply(summ)
        ga = cc[(cc.h == h)].copy()
        ga["wq"] = ga.groupby("off")["wid"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False))
        out[f"choppy calm h{h} all offsets by widening tercile (mean ex)"] = ga.groupby("wq")["ex"].agg(["count", "mean", "median"])
    # choppy calm overall vs other regimes, h10 off0 (is choppy calm itself weak?)
    out["h10 off0 all regimes mean ex"] = d[(d.h == 10) & (d.off == 0)].groupby("reg").apply(summ)
    return out

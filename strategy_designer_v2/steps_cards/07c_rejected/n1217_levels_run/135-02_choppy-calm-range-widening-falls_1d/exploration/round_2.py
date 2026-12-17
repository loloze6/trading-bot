def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; rr = (b["high"] - b["low"]) / c
            wid = rr.rolling(10).mean() / rr.rolling(90, min_periods=60).mean() - 1
            past = c / c.shift(10) - 1
            dn = (c < c.shift(1)).astype(float)
            # share of range on down days over last 10 days
            downrange = (rr * dn).rolling(10).sum() / rr.rolling(10).sum()
            n = len(b)
            for h in (10, 20):
                for off in range(0, h):
                    for i in range(off, n - h, h):
                        rows.append(dict(coin=coin, win=w, h=h, off=off, i=i,
                            day=str(b["timestamp"].iloc[i])[:10],
                            reg=f'{b["regime_trend"].iloc[i]}_{b["regime_agitation"].iloc[i]}',
                            fc=b["forecast"].iloc[i], wid=wid.iloc[i], past=past.iloc[i],
                            dr=downrange.iloc[i],
                            fwd=c.iloc[i + h] / c.iloc[i] - 1))
    d = pd.DataFrame(rows)
    base = d[d.off == 0]
    drift = base.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(drift, on=["coin", "h"])
    d["ex"] = d["fwd"] - d["drift"]
    out = {}
    def summ(g):
        dd = g.groupby("day")["ex"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(dd), mean_ex=g["ex"].mean(), t=t, share_up=(g["fwd"] > 0).mean()))
    cc0 = d[(d.reg == "choppy_calm") & (d.off == 0)]
    s = cc0[(cc0.h == 10) & (cc0.fc < 0)]
    wts = -s["fc"]
    out["step5 replica: weighted short-side excess h10"] = pd.Series(dict(
        wmean_short=float((-(s["ex"]) * wts).sum() / wts.sum()), n=len(s),
        mean_drift_cases=s["drift"].mean(), mean_fwd=s["fwd"].mean()))
    out["drift per coin h10"] = drift.xs(10, level="h")
    # all offsets: robustness of choppy calm signal on/off
    cc = d[d.reg == "choppy_calm"]
    out["choppy calm by offset h10, signal on mean_ex"] = cc[(cc.h == 10) & (cc.fc < 0)].groupby("off")["ex"].agg(["count", "mean"])
    out["choppy calm by offset h10, signal off mean_ex"] = cc[(cc.h == 10) & (cc.fc == 0)].groupby("off")["ex"].agg(["count", "mean"])
    # widening graded by sign of past move, offset 0, h10 and h20
    for h in (10, 20):
        g = cc0[(cc0.h == h) & cc0.wid.notna()].copy()
        g["pd"] = np.where(g.past < 0, "down", "up")
        g["wbin"] = np.where(g.wid > 0, "widened", "narrowed")
        out[f"choppy calm h{h} by past10d x widening"] = g.groupby(["pd", "wbin"]).apply(summ)
        out[f"choppy calm h{h} corr ex vs wid*sign(past) and dr"] = pd.Series(dict(
            n=len(g), r_wid=g.wid.corr(g.ex), r_signedwid=(g.wid * np.sign(g.past)).corr(g.ex),
            r_past=g.past.corr(g.ex), r_downrange=g.dr.corr(g.ex)))
    g = cc0[(cc0.h == 10)]
    out["choppy calm h10 excl LTC, signal on/off"] = g[g.coin != "LTCUSD"].assign(sig=np.where(g[g.coin != "LTCUSD"].fc < 0, "on", "off")).groupby("sig").apply(summ)
    out["choppy calm h10 all, by coin"] = g.groupby("coin").apply(summ)
    return out

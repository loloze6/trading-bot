def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; rr = (b["high"] - b["low"]) / c
            wid = rr.rolling(10).mean() / rr.rolling(90, min_periods=60).mean() - 1
            rec = b.get("debug_info.components.range_widening.last_history_value")
            ret10past = c / c.shift(10) - 1
            n = len(b)
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i,
                        day=str(b["timestamp"].iloc[i])[:10],
                        reg=f'{b["regime_trend"].iloc[i]}_{b["regime_agitation"].iloc[i]}',
                        fc=b["forecast"].iloc[i], wid=wid.iloc[i],
                        widrec=(rec.iloc[i] if rec is not None else np.nan),
                        past=ret10past.iloc[i],
                        fwd=c.iloc[i + h] / c.iloc[i] - 1))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    out = {}
    def summ(g):
        x = g["ex"].dropna()
        dd = g.groupby("day")["ex"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series(dict(n=len(x), days=len(dd), mean_ex=x.mean(), t_daypooled=t, share_up=(g["fwd"] > 0).mean()))
    cc = d[d.reg == "choppy_calm"]
    out["choppy calm, signal on (fc<0), by horizon"] = cc[cc.fc < 0].groupby("h").apply(summ)
    out["choppy calm, signal off (fc==0), by horizon"] = cc[cc.fc == 0].groupby("h").apply(summ)
    d10 = d[(d.h == 10) & d.wid.notna()].copy()
    d10["wq"] = d10.groupby("reg")["wid"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["lo", "mid", "hi"]) if len(s) >= 9 else np.nan)
    out["h10 by regime x widening tercile"] = d10.groupby(["reg", "wq"]).apply(summ)
    out["h10 corr widening vs excess by regime"] = d10.groupby("reg").apply(lambda g: pd.Series(dict(n=len(g), r=g["wid"].corr(g["ex"]), spearman=stats.spearmanr(g["wid"], g["ex"])[0] if len(g) > 3 else np.nan)))
    c10 = cc[(cc.h == 10) & (cc.fc < 0)].copy()
    c10["pastsign"] = np.where(c10["past"] < 0, "past10d_down", "past10d_up")
    out["choppy calm signal h10 by past 10d sign"] = c10.groupby("pastsign").apply(summ)
    out["choppy calm signal h10 by coin"] = c10.groupby("coin").apply(summ)
    c10["fq"] = pd.qcut(c10["fc"].rank(method="first"), 3, labels=["strong", "mid", "weak"])
    out["choppy calm signal h10 by forecast tercile"] = c10.groupby("fq").apply(summ)
    out["choppy calm signal h10 by window"] = c10.groupby("win").apply(summ)
    return out

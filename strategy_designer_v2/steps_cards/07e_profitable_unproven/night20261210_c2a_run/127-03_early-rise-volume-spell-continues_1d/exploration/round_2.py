def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    for H in (5, 10):
        rows = []
        for coin, ws in bars.items():
            allg = []
            for w, b in ws.items():
                c = b["close"].values
                allg += [c[i+H]/c[i]-1 for i in range(0, len(b)-H, H)]
            cm = np.mean(allg) if allg else np.nan
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                c = b["close"].values; v = b["volume"].values
                s = pd.Series(c)
                sma = s.rolling(20).mean().values
                sd = s.pct_change().rolling(20).std().values
                dist = (c/sma-1)/sd
                vr = np.log(pd.Series(v).rolling(5).mean()/pd.Series(v).shift(5).rolling(30).mean()).values
                r5 = c/np.r_[np.full(5, np.nan), c[:-5]] - 1
                for i in range(0, len(b)-H, H):
                    rows.append(dict(coin=coin, w=w, tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                        ex=c[i+H]/c[i]-1-cm, dist=dist[i], vr=vr[i], r5=r5[i],
                        day=pd.Timestamp(b["timestamp"].iloc[i]).floor("D"),
                        year=pd.Timestamp(b["timestamp"].iloc[i]).year))
        g = pd.DataFrame(rows).dropna(subset=["dist", "vr", "ex"])
        ris = g[g.tr == "rising"].copy()
        def summ(x):
            n = len(x)
            return pd.Series(dict(n=n, mean_ex=x.ex.mean(), t=x.ex.mean()/(x.ex.std()/np.sqrt(n)) if n > 2 else np.nan))
        ris["dq"] = pd.qcut(ris.dist, 5, labels=False)
        out[f"H{H} rising: stretch quintile"] = ris.groupby("dq").apply(summ)
        out[f"H{H} rising: stretch quintile x agitation"] = ris.groupby(["ag", "dq"]).apply(summ)
        # graded slopes with day-clustered t (sum of residual per day)
        for name, sub in [("all rising", ris), ("rising heavy", ris[ris.vr > 0]), ("rising agitated", ris[ris.ag == "agitated"]), ("rising calm", ris[ris.ag == "calm"])]:
            res = {}
            for var in ["dist", "vr", "r5"]:
                x = sub[var]; y = sub.ex
                m = x.notna()
                x, y, dd = x[m], y[m], sub.day[m]
                sl, ic, rr, p, se = stats.linregress(x, y)
                res[var] = f"slope {sl:.4f} t {sl/se:.2f} n {len(x)}"
            out[f"H{H} slopes {name}"] = pd.Series(res)
        out[f"H{H} rising top stretch quintile by year"] = ris[ris.dq == 4].groupby("year").apply(summ)
        out[f"H{H} rising top stretch quintile by coin"] = ris[ris.dq == 4].groupby("coin").apply(summ)
    return out

def explore(data):
    import numpy as np, pandas as pd
    rows = []; allgrid = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float); n = len(c)
            up = (np.diff(c, prepend=np.nan) > 0).astype(float)
            r6 = pd.Series(c).pct_change(6).values
            r1 = pd.Series(c).pct_change(1).values
            share = pd.Series(up).rolling(6).sum().values / 6
            run = np.zeros(n); rungain = np.zeros(n)
            for i in range(1, n):
                if c[i] > c[i-1]:
                    run[i] = run[i-1] + 1
                else:
                    run[i] = 0
            for i in range(n):
                k = int(run[i]); rungain[i] = c[i]/c[i-k]-1 if k > 0 else 0
            vol = pd.Series(r1).rolling(36).std().values
            fall = (b["regime"].values == "unknown")
            for h in (6, 12, 18, 36):
                for i in range(0, n - h, h):
                    allgrid.append((coin, h, c[i+h]/c[i]-1))
                    rows.append(dict(coin=coin, w=w, h=h, fwd=c[i+h]/c[i]-1, r6=r6[i], share=share[i],
                                     run=run[i], rg=rungain[i], vol=vol[i], fall=fall[i],
                                     day=str(b["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows)
    g = pd.DataFrame(allgrid, columns=["coin","h","ret"])
    drift = g.groupby(["coin","h"])["ret"].mean()
    d["drift"] = [drift[(a,b_)] for a,b_ in zip(d.coin, d.h)]
    d["ex_short"] = -(d.fwd - d.drift); d["tot_short"] = -d.fwd
    d["r6z"] = d.r6 / (d.vol*np.sqrt(6)); d["rgz"] = d.rg/(d.vol*np.sqrt(d.run.clip(lower=1)))
    def summ(x):
        x = x.dropna(subset=["ex_short"])
        if len(x) < 5: return pd.Series(dict(n=len(x)))
        dd = x.groupby("day")["ex_short"].sum(); G = len(dd)
        se = np.sqrt((dd**2).sum() * G/(G-1)) / len(x)
        dev = x.ex_short - x.ex_short.mean()
        dd2 = dev.groupby(x.day).sum(); se = np.sqrt((dd2**2).sum()*G/(G-1))/len(x)
        return pd.Series(dict(n=len(x), days=G, mean_ex=x.ex_short.mean()*100, t=x.ex_short.mean()/se,
                              mean_tot=x.tot_short.mean()*100))
    out = {}
    fr = d[d.fall & (d.r6 > 0)].copy()
    out["falling rise by h"] = fr.groupby("h").apply(summ)
    out["falling nonrise by h"] = d[d.fall & (d.r6 <= 0)].groupby("h").apply(summ)
    out["nonfalling rise by h"] = d[~d.fall & (d.r6 > 0)].groupby("h").apply(summ)
    fr["sb"] = np.where(fr.share >= 0.8, "hi>=5/6", np.where(fr.share >= 0.6, "mid4/6", "lo<=3/6"))
    out["falling rise by h, share band"] = fr.groupby(["h","sb"]).apply(summ)
    fr["zq"] = fr.groupby("h")["r6z"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["falling rise by h, r6z tercile"] = fr.groupby(["h","zq"]).apply(summ)
    fa = d[d.fall].copy(); fa["rb"] = fa.run.clip(upper=4)
    out["falling all by h, run(cap4)"] = fa.groupby(["h","rb"]).apply(summ)
    fr18 = fr[fr.h == 18]
    out["corr share vs ex h18 falling rise"] = float(fr18[["share","ex_short"]].corr().iloc[0,1])
    out["corr r6z vs ex h18 falling rise"] = float(fr18[["r6z","ex_short"]].corr().iloc[0,1])
    nf = d[~d.fall & (d.r6 > 0)].copy()
    nf["sb"] = np.where(nf.share >= 0.8, "hi>=5/6", np.where(nf.share >= 0.6, "mid4/6", "lo<=3/6"))
    out["nonfalling rise by h, share band"] = nf.groupby(["h","sb"]).apply(summ)
    return out

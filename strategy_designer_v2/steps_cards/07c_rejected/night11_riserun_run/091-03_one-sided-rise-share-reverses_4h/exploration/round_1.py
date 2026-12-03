def explore(data):
    import numpy as np, pandas as pd
    rows = []
    allgrid = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            n = len(c)
            up = (np.diff(c, prepend=np.nan) > 0).astype(float)
            r6 = pd.Series(c).pct_change(6).values
            share = pd.Series(up).rolling(6).sum().values / 6
            # consecutive up-bar run ending at t
            run = np.zeros(n)
            for i in range(1, n):
                run[i] = run[i-1] + 1 if c[i] > c[i-1] else 0
            fall = (b["regime"].values == "unknown")
            fc = b["forecast"].values
            for h in (6, 18, 36):
                for i in range(0, n - h, h):
                    allgrid.append((coin, w, h, c[i+h]/c[i]-1))
                    rows.append(dict(coin=coin, w=w, h=h, t=i, fwd=c[i+h]/c[i]-1,
                                     r6=r6[i], share=share[i], run=run[i], fall=fall[i],
                                     fc=fc[i], day=str(b["timestamp"].iloc[i])[:10],
                                     year=str(b["timestamp"].iloc[i])[:4]))
    d = pd.DataFrame(rows)
    g = pd.DataFrame(allgrid, columns=["coin","w","h","ret"])
    drift = g.groupby(["coin","h"])["ret"].mean()
    d["drift"] = [drift[(a,b_)] for a,b_ in zip(d.coin, d.h)]
    d["ex_short"] = -(d.fwd - d.drift)
    d["tot_short"] = -d.fwd
    def summ(x):
        if len(x) < 3: return pd.Series(dict(n=len(x)))
        dd = x.groupby("day")["ex_short"].sum()
        t = x.ex_short.mean() / (dd.std(ddof=1)/np.sqrt(len(dd))) * len(dd) / len(x) if len(dd) > 1 else np.nan
        return pd.Series(dict(n=len(x), mean_ex=x.ex_short.mean()*100, t=t, mean_tot=x.tot_short.mean()*100))
    out = {}
    rise = d[(d.r6 > 0)]
    out["falling rise cases by horizon"] = rise[rise.fall].groupby("h").apply(summ)
    out["falling non-rise by horizon"] = d[(d.fall) & (d.r6 <= 0)].groupby("h").apply(summ)
    out["nonfalling rise by horizon"] = d[(~d.fall) & (d.r6 > 0)].groupby("h").apply(summ)
    f18 = rise[(rise.fall) & (rise.h == 18)].copy()
    out["falling rise h18 by share"] = f18.groupby("share").apply(summ)
    out["falling rise h18 by run"] = f18.assign(rb=f18.run.clip(upper=5)).groupby("rb").apply(summ)
    f18["r6q"] = pd.qcut(f18.r6, 4, labels=False)
    out["falling rise h18 by r6 quartile"] = f18.groupby("r6q").apply(summ)
    out["falling rise h18 by coin"] = f18.groupby("coin").apply(summ)
    out["falling rise h18 by year"] = f18.groupby("year").apply(summ)
    f6 = rise[(rise.fall) & (rise.h == 6)].copy()
    out["falling rise h6 by share"] = f6.groupby("share").apply(summ)
    f36 = rise[(rise.fall) & (rise.h == 36)].copy()
    out["falling rise h36 by share"] = f36.groupby("share").apply(summ)
    return out

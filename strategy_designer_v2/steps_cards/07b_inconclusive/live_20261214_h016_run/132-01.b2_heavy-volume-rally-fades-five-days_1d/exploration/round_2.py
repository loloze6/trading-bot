def explore(data):
    import numpy as np, pandas as pd
    drift = {}
    for coin, ws in data["bars"].items():
        allr = {h: [] for h in (1,2,3,5,10)}
        for w, b in ws.items():
            c = b["close"].values
            for h in allr:
                idx = np.arange(0, len(c)-h, h)
                allr[h].extend(list(c[idx+h]/c[idx]-1))
        drift[coin] = {h: np.mean(v) for h, v in allr.items()}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            z = r/r.rolling(20).std()
            vr = b["volume"]/b["volume"].shift(1).rolling(20).mean()
            reg = (b["regime_trend"]=="choppy") & (b["regime_agitation"]=="agitated")
            n = len(b)
            last_sig = -100
            for i in range(n):
                sig = bool(reg.iloc[i]) and (z.iloc[i] >= 2)
                d = dict(coin=coin, w=w, i=i, z=z.iloc[i], vr=vr.iloc[i], reg=bool(reg.iloc[i]),
                         fc=b["forecast"].iloc[i], sig=sig,
                         trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                         day=str(b["timestamp"].iloc[i])[:10], year=str(b["timestamp"].iloc[i])[:4],
                         **{f"f{h}": (c.iloc[i+h]/c.iloc[i]-1) if i+h<n else np.nan for h in (1,2,3,5,10)})
                d["spaced"] = sig and (i - last_sig >= 5)
                if d["spaced"]: last_sig = i
                rows.append(d)
    df = pd.DataFrame(rows)
    def summ(sub, h):
        sub = sub.dropna(subset=[f"f{h}"])
        if len(sub)==0: return pd.Series(dict(n=0))
        u = -(sub[f"f{h}"] - sub["coin"].map(lambda k: drift[k][h]))
        g = u.groupby(sub["day"]).sum()
        t = g.mean()/(g.std(ddof=1)/np.sqrt(len(g))) if len(g)>1 else np.nan
        return pd.Series(dict(n=len(sub), days=len(g), unusual=u.mean(), total=(-sub[f"f{h}"]).mean(),
                              t_day=t, median=u.median(), share_pos=(u>0).mean()))
    out = {}
    out["forecast<=-2 bars, all / on grid5"] = pd.Series(dict(all=int((df.fc<=-2).sum()), grid=int(((df.fc<=-2)&(df.i%5==0)).sum()),
                                                            sig_bars=int(df.sig.sum()), spaced=int(df.spaced.sum())))
    sp = df[df.spaced].copy()
    out["spaced signals by horizon"] = pd.DataFrame({f"h{h}": summ(sp, h) for h in (1,2,3,5,10)}).T
    sp["vhalf"] = np.where(sp["vr"] > sp["vr"].median(), "heavy", "light")
    out["spaced h5 by volume half"] = pd.DataFrame({k: summ(v,5) for k,v in sp.groupby("vhalf")}).T
    out["spaced h5 by coin"] = pd.DataFrame({k: summ(v,5) for k,v in sp.groupby("coin")}).T
    out["spaced h5 by year"] = pd.DataFrame({k: summ(v,5) for k,v in sp.groupby("year")}).T
    a = df[(df.z>=2) & (df.trend!="unknown")].copy()
    sp2 = a[a.i>=0]
    out["z>=2 by regime h5 (all bars, overlapping)"] = pd.DataFrame({f"{k[0]}-{k[1]}": summ(v,5) for k,v in sp2.groupby(["trend","agit"])}).T
    return out

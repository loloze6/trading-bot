def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allret = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            z1 = r1 / sd
            s30 = (c / c.shift(30) - 1) / sd
            s5 = (c / c.shift(5) - 1) / sd
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, n, h)
                allret[h] += list(fwd.iloc[idx].dropna())
                for i in idx:
                    if pd.notna(fwd.iloc[i]) and reg.iloc[i] and pd.notna(sd.iloc[i]):
                        rows.append(dict(coin=coin, w=w, h=h, fwd=fwd.iloc[i], z1=z1.iloc[i], s30=s30.iloc[i],
                                         s5=s5.iloc[i], year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                         fc=b["forecast"].iloc[i]))
        for h in H:
            drift[(coin, h)] = np.mean(allret[h]) if allret[h] else np.nan
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd"] - [drift[(c, h)] for c, h in zip(df.coin, df.h)]
    out = {}
    slopes = []
    for h in H:
        d = df[df.h == h]
        for var in ["z1", "s5", "s30"]:
            x = (-d[var]).clip(lower=0)
            m = x.notna()
            lr = stats.linregress(x[m], d["ex"][m])
            slopes.append(dict(h=h, var=var, n=int(m.sum()), slope=lr.slope, t=lr.slope / lr.stderr,
                               corr_raw=np.corrcoef(d[var][m], d["ex"][m])[0, 1]))
    out["slopes (fall clipped, excess)"] = pd.DataFrame(slopes)
    q = []
    for h in [3, 10]:
        d = df[df.h == h].dropna(subset=["s30", "z1"])
        for var in ["z1", "s30"]:
            d = d.assign(qq=pd.qcut(d[var], 5, labels=False))
            g = d.groupby("qq").agg(n=("ex", "size"), lo=(var, "min"), hi=(var, "max"), ex=("ex", "mean"),
                                    fwd=("fwd", "mean"), up=("fwd", lambda s: (s > 0).mean()))
            g["h"] = h; g["var"] = var
            q.append(g.reset_index())
    out["quintiles"] = pd.concat(q)
    d = df[df.h == 10]
    out["h10 by coin"] = d.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"),
                                                corr_s30=("ex", lambda s: np.corrcoef(d.loc[s.index, "s30"].fillna(0), s)[0, 1]))
    out["h10 by year"] = d.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"), s30=("s30", "mean"))
    d3 = df[df.h == 3]
    out["h3 by year"] = d3.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"),
                                               corr_z1=("ex", lambda s: np.corrcoef(d3.loc[s.index, "z1"].fillna(0), s)[0, 1]))
    return out

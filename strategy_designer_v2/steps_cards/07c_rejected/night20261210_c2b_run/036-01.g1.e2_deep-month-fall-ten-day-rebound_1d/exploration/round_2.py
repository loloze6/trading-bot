def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        acc = {3: [], 10: []}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change(); sd = r1.rolling(30).std()
            feats = dict(z1=r1 / sd, s5=(c / c.shift(5) - 1) / sd, s10=(c / c.shift(10) - 1) / sd,
                         s30=(c / c.shift(30) - 1) / sd, fc=b["forecast"].astype(float))
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in [3, 10]:
                fwd = c.shift(-h) / c - 1
                acc[h] += list(fwd.iloc[np.arange(0, n, h)].dropna())
                for off in range(h):
                    for i in np.arange(off, n, h):
                        if pd.notna(fwd.iloc[i]) and reg.iloc[i] and pd.notna(sd.iloc[i]):
                            r = dict(coin=coin, h=h, off=off, fwd=fwd.iloc[i])
                            for k, v in feats.items(): r[k] = v.iloc[i]
                            rows.append(r)
        for h in [3, 10]: drift[(coin, h)] = np.mean(acc[h])
    df = pd.DataFrame(rows)
    df["ex"] = df["fwd"] - [drift[(c, h)] for c, h in zip(df.coin, df.h)]
    out = {}
    res = []
    for h in [3, 10]:
        for var in ["z1", "s5", "s10", "s30", "fc"]:
            ts, sl, ns, cr = [], [], [], []
            for off in range(h):
                d = df[(df.h == h) & (df.off == off)].dropna(subset=[var])
                x = d[var] if var == "fc" else (-d[var]).clip(lower=0)
                if len(d) < 10 or x.std() == 0: continue
                lr = stats.linregress(x, d["ex"])
                ts.append(lr.slope / lr.stderr); sl.append(lr.slope); ns.append(len(d))
                cr.append(np.corrcoef(d[var], d["ex"])[0, 1])
            res.append(dict(h=h, var=var, grids=len(ts), n_mean=np.mean(ns), t_mean=np.mean(ts),
                            t_min=np.min(ts), t_max=np.max(ts), share_t_pos=np.mean(np.array(ts) > 0),
                            corr_raw_mean=np.mean(cr)))
    out["slope t across grid offsets (clipped fall, excess)"] = pd.DataFrame(res)
    d = df[df.h == 10].dropna(subset=["s30", "s5"])
    for var in ["s30", "s5", "fc"]:
        d = d.assign(q=pd.qcut(d[var].rank(method="first"), 5, labels=False))
        out[f"h10 quintiles {var} (all offsets pooled, overlapping)"] = d.groupby("q").agg(
            n=("ex", "size"), lo=(var, "min"), hi=(var, "max"), ex=("ex", "mean"), up=("fwd", lambda s: (s > 0).mean()))
    out["h10 regime mean excess by coin (pooled offsets)"] = d.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"),
        corr_s30=("ex", lambda s: np.corrcoef(d.loc[s.index, "s30"], s)[0, 1]),
        corr_s5=("ex", lambda s: np.corrcoef(d.loc[s.index, "s5"], s)[0, 1]))
    d0 = df[(df.h == 10) & (df.off == 0)]
    out["h10 grid0 mean excess t"] = float(d0.ex.mean() / (d0.ex.std() / np.sqrt(len(d0))))
    out["h10 grid0 n"] = int(len(d0))
    return out

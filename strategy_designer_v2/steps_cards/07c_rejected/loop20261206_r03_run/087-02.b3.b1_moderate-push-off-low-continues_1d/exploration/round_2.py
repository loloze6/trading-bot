def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    H = [3, 5]
    drift = {}
    for c in bars:
        for h in H:
            vals = []
            for w, df in bars[c].items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    vals.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(vals)
    rows = []
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True)
            cl = df["close"]; r = cl.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            low3 = cl.rolling(3).min()
            push = (cl - low3) / low3 / sd
            z3 = (cl / cl.shift(3) - 1) / (sd * np.sqrt(3))
            z5 = (cl / cl.shift(5) - 1) / (sd * np.sqrt(5))
            z10 = (cl / cl.shift(10) - 1) / (sd * np.sqrt(10))
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            for h in H:
                fwd = cl.shift(-h) / cl - 1
                for i in range(0, len(df) - h, h):
                    if not ra.iloc[i]:
                        continue
                    rows.append(dict(coin=c, win=w, h=h, push=push.iloc[i], z3=z3.iloc[i], z5=z5.iloc[i],
                                     z10=z10.iloc[i], fwd=fwd.iloc[i], ex=fwd.iloc[i] - drift[(c, h)],
                                     usd=sd.iloc[i] * np.sqrt(h), day=day.iloc[i],
                                     year=day.iloc[i].year))
    d = pd.DataFrame(rows).dropna(subset=["push", "z3", "z5", "fwd"])
    d["exs"] = d.ex / d.usd
    out = {}
    def summ(g):
        n = len(g); m = g.ex.mean()
        dd = g.groupby("day").ex.sum(); nd = len(dd)
        tday = m * n / (dd.std(ddof=1) * np.sqrt(nd)) if nd > 1 else np.nan
        return pd.Series(dict(n=n, days=nd, mean_ex=m, t_day=tday, strength=g.exs.mean(), mean_fwd=g.fwd.mean()))
    # graded check of scaled rises, positive side only
    for v in ["z3", "z5", "z10"]:
        g = d[(d[v] > 0)]
        q = pd.cut(g[v], [0, 0.5, 1, 1.5, 2, 3, 99])
        out[f"by_{v}_pos"] = g.groupby(["h", q]).apply(summ).reset_index()
    sl = []
    for h in H:
        for v in ["push", "z3", "z5", "z10"]:
            g = d[(d.h == h) & (d[v] > 0)].dropna(subset=[v])
            res = stats.linregress(g[v], g.exs)
            sl.append(dict(h=h, var=v, slope=res.slope, t=res.slope / res.stderr, n=len(g)))
    out["slopes_pos_side"] = pd.DataFrame(sl)
    # strong push bucket robustness
    s = d[(d.h == 3) & (d.push > 1.0) & (d.push <= 1.732)]
    out["push1_1.73_h3_by_coin"] = s.groupby("coin").apply(summ)
    out["push1_1.73_h3_by_year"] = s.groupby("year").apply(summ)
    s2 = d[(d.h == 3) & (d.push > 0) & (d.push <= 1.0)]
    out["push0_1_h3_by_year"] = s2.groupby("year").apply(summ)
    z = d[(d.h == 3) & (d.z5 > 1)]
    out["z5_gt1_h3_by_year"] = z.groupby("year").apply(summ)
    out["z5_gt1_h3_by_coin"] = z.groupby("coin").apply(summ)
    return out

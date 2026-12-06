def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values
            n = len(b)
            rng = h - l
            cl = np.where(rng > 0, (c - l) / np.where(rng > 0, rng, 1), np.nan)
            fc = b["forecast"].values
            pv = b["debug_info.components.close_loc.post_pipeline_value"].values if "debug_info.components.close_loc.post_pipeline_value" in b else np.full(n, np.nan)
            for H in (1, 2, 3):
                for i in range(0, n - H, H):
                    rows.append(dict(coin=coin, win=w, H=H, ts=b["timestamp"].iloc[i], cl=cl[i],
                                     fc=fc[i], pv=pv[i], ret=c[i+H]/c[i]-1,
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["mu"] = df.groupby(["coin", "H"])["ret"].transform("mean")
    df["ex"] = df["ret"] - df["mu"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    reg = df[(df.tr == "choppy") & (df.ag == "calm")].dropna(subset=["cl"]).copy()
    out = {}
    def dct(s, d):
        x = pd.DataFrame({"v": s.values, "d": d.values}).groupby("d").v.sum()
        m = s.mean(); D = len(x)
        dev = pd.DataFrame({"v": (s - m).values, "d": d.values}).groupby("d").v.sum()
        se = np.sqrt((dev**2).sum() * D/(D-1)) / len(s)
        return m, m/se, D
    res = {}
    for H in (1, 2, 3):
        g = reg[reg.H == H].copy()
        # short gain graded by raw close location: cl * (-ex)
        m, t, D = dct(g.cl * (-g.ex), g.day); res[(H, "cl*short_ex")] = dict(mean_pct=m*100, t=t, days=D, n=len(g))
        # centred within regime: (cl - mean cl) * (-ex)  (pure grading, drift removed)
        m, t, D = dct((g.cl - g.cl.mean()) * (-g.ex), g.day); res[(H, "centred cl*short_ex")] = dict(mean_pct=m*100, t=t, days=D, n=len(g))
        # forecast-based (as plan)
        gg = g.dropna(subset=["fc"])
        m, t, D = dct((-gg.fc/10) * (-gg.ex), gg.day); res[(H, "fc*short_ex")] = dict(mean_pct=m*100, t=t, days=D, n=len(gg))
        m, t, D = dct(-g.ex, g.day); res[(H, "plain short_ex")] = dict(mean_pct=m*100, t=t, days=D, n=len(g))
        m, t, D = dct(-g.ret, g.day); res[(H, "plain short total")] = dict(mean_pct=m*100, t=t, days=D, n=len(g))
    out["graded measures by horizon (day-clustered t)"] = pd.DataFrame(res).T
    r1 = reg[reg.H == 1].dropna(subset=["fc"])
    out["H1 corr raw cl vs forecast"] = float(r1.cl.corr(-r1.fc))
    r1 = r1.copy(); r1["fq"] = pd.qcut(-r1.fc.rank(method="first"), 3, labels=False)
    out["H1 short_ex by forecast tercile (0=largest short)"] = r1.groupby("fq").apply(lambda g: pd.Series(dict(n=len(g), cl_mean=g.cl.mean(), short_ex_pct=-g.ex.mean()*100)))
    r2 = reg[reg.H == 2].copy(); r2["t3"] = pd.qcut(r2.cl, 3, labels=False)
    out["H2 top-tercile short_ex by coin"] = r2[r2.t3 == 2].groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), short_ex_pct=-g.ex.mean()*100)))
    out["H2 top minus bottom tercile short_ex by year"] = r2.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), top=-g[g.t3==2].ex.mean()*100, bottom=-g[g.t3==0].ex.mean()*100)))
    # other regimes H2 top tercile
    a2 = df[df.H == 2].dropna(subset=["cl"]).copy()
    a2["t3"] = a2.groupby(["tr","ag"]).cl.transform(lambda s: pd.qcut(s, 3, labels=False))
    out["H2 short_ex top minus bottom tercile, by regime"] = a2.groupby(["tr","ag"]).apply(lambda g: pd.Series(dict(n=len(g), top=-g[g.t3==2].ex.mean()*100, bottom=-g[g.t3==0].ex.mean()*100)))
    return out

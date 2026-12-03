def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; h = b["high"].values; l = b["low"].values
            n = len(b); rng = h - l
            cl = np.where(rng > 0, (c - l) / np.where(rng > 0, rng, 1), np.nan)
            for H in (1, 2, 3):
                for i in range(0, n - H, H):
                    rows.append(dict(coin=coin, win=w, H=H, ts=b["timestamp"].iloc[i], cl=cl[i],
                                     ret=c[i+H]/c[i]-1, dret=c[i]/c[i-1]-1 if i > 0 else np.nan,
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["mu"] = df.groupby(["coin", "H"])["ret"].transform("mean")
    df["sd"] = df.groupby(["coin", "H"])["ret"].transform("std")
    df["ex"] = df["ret"] - df["mu"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    reg = df[(df.tr == "choppy") & (df.ag == "calm")].dropna(subset=["cl"]).copy()
    def dct(s, d):
        m = s.mean()
        dev = pd.DataFrame({"v": (s - m).values, "d": d.values}).groupby("d").v.sum()
        D = len(dev); se = np.sqrt((dev**2).sum() * D/(D-1)) / len(s)
        return pd.Series(dict(n=len(s), days=D, mean_pct=m*100, t=m/se))
    out = {}
    res = {}
    for H in (1, 2, 3):
        g = reg[reg.H == H].copy()
        g["q"] = pd.qcut(g.cl, 5, labels=False)
        for q in range(5):
            s = g[g.q == q]
            r = dct(-s.ex, s.day); r["total_short_pct"] = -s.ret.mean()*100
            r["strength"] = (-s.ex / s.sd).mean()
            res[(H, q)] = r
    out["short excess by cl quintile and horizon (day t)"] = pd.DataFrame(res).T
    g2 = reg[reg.H == 2].copy()
    out["H2 centred-cl grading by coin"] = g2.groupby("coin").apply(lambda g: dct((g.cl - g.cl.mean()) * (-g.ex), g.day))
    out["H2 centred-cl grading by window"] = g2.groupby("win").apply(lambda g: pd.Series(dict(n=len(g), m=((g.cl - g.cl.mean()) * (-g.ex)).mean()*100)))
    g2["up"] = g2.dret > 0
    out["H2 centred grading, up-day vs down-day closes"] = g2.dropna(subset=["dret"]).groupby("up").apply(lambda g: dct((g.cl - g.cl.mean()) * (-g.ex), g.day))
    return out

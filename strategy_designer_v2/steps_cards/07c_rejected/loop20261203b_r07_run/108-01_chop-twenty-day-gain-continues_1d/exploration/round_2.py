def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    h = 5
    rows = []
    for coin, wins in bars.items():
        allr = []
        recs = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            hi = df["high"].astype(float).rolling(30, min_periods=30).max().values
            lo = df["low"].astype(float).rolling(30, min_periods=30).min().values
            lr = np.log(df["close"].astype(float)).diff()
            vol20 = lr.rolling(20, min_periods=20).std().values
            n = len(c)
            for i in range(0, n - h, h):
                allr.append(c[i + h] / c[i] - 1)
            for off in range(h):
                for i in range(off, n - h, h):
                    reg = (df["regime_trend"].iloc[i] == "choppy") and (df["regime_agitation"].iloc[i] == "agitated")
                    if not reg or i < 20:
                        continue
                    g20 = c[i] / c[i - 20] - 1
                    g10 = c[i] / c[i - 10] - 1
                    g5 = c[i] / c[i - 5] - 1
                    g40 = c[i] / c[i - 40] - 1 if i >= 40 else np.nan
                    pos = (c[i] - lo[i]) / (hi[i] - lo[i]) if (not np.isnan(hi[i]) and hi[i] > lo[i]) else np.nan
                    z = np.log(c[i] / c[i - 20]) / (vol20[i] * np.sqrt(20)) if vol20[i] > 0 else np.nan
                    recs.append(dict(coin=coin, win=w, off=off, day=str(df["timestamp"].iloc[i])[:10],
                                     yr=pd.Timestamp(df["timestamp"].iloc[i]).year, r=c[i + h] / c[i] - 1,
                                     g20=g20, g10=g10, g5=g5, g40=g40, pos=pos, z=z))
        d = np.mean(allr)
        for x in recs:
            x["ex"] = x["r"] - d
        rows += recs
    D = pd.DataFrame(rows)
    def dt(s, days):
        g = s.groupby(days).sum()
        return s.mean() / (g.std(ddof=1) * np.sqrt(len(g)) / len(s)) if len(g) > 2 else np.nan
    # per-offset robustness
    res = []
    for off, G in D.groupby("off"):
        P = G[G.g20 > 0]
        res.append(dict(off=off, n=len(G), npos=len(P), pos_ex=P.ex.mean(), pos_t=dt(P.ex, P.day),
                        neg_ex=G[G.g20 <= 0].ex.mean(), corr_g20=G[["g20", "ex"]].corr().iloc[0, 1],
                        corr_z=G[["z", "ex"]].dropna().corr().iloc[0, 1], corr_pos=G[["pos", "ex"]].dropna().corr().iloc[0, 1]))
    out["per grid offset"] = pd.DataFrame(res)
    # all offsets pooled (overlapping, descriptive): quintiles
    for v in ["g20", "z", "pos", "g10", "g40"]:
        G = D.dropna(subset=[v]).copy()
        G["q"] = pd.qcut(G[v], 5, labels=False, duplicates="drop")
        out[f"pooled by {v} quintile"] = G.groupby("q").agg(n=("ex", "size"), v=(v, "mean"), ex=("ex", "mean"), tot=("r", "mean"))
    # g20>0: by coin and year pooled
    P = D[D.g20 > 0]
    out["g20>0 by coin"] = P.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"), share_up=("r", lambda s: (s > 0).mean()))
    out["g20>0 by year"] = P.groupby("yr").agg(n=("ex", "size"), ex=("ex", "mean"))
    out["g20<=0 by coin"] = D[D.g20 <= 0].groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"))
    # strong g20 with recent pullback vs not
    S = D[D.g20 > 0].copy()
    S["pull"] = np.where(S.g5 < 0, "g5<0", "g5>=0")
    out["g20>0 split by 5d"] = S.groupby("pull").agg(n=("ex", "size"), ex=("ex", "mean"), g20=("g20", "mean"))
    out["all in-regime mean ex"] = float(D.ex.mean())
    return out

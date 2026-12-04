def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    def build(h):
        rows = []
        for coin, wins in bars.items():
            allr = []
            recs = []
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"].astype(float).values
                hi = df["high"].astype(float).rolling(30, min_periods=30).max().values
                lo = df["low"].astype(float).rolling(30, min_periods=30).min().values
                n = len(c)
                for i in range(0, n - h, h):
                    r = c[i + h] / c[i] - 1
                    allr.append(r)
                    g20 = c[i] / c[i - 20] - 1 if i >= 20 else np.nan
                    g5 = c[i] / c[i - 5] - 1 if i >= 5 else np.nan
                    pos = (c[i] - lo[i]) / (hi[i] - lo[i]) if (not np.isnan(hi[i]) and hi[i] > lo[i]) else np.nan
                    yr = pd.Timestamp(df["timestamp"].iloc[i]).year
                    reg = (df["regime_trend"].iloc[i] == "choppy") and (df["regime_agitation"].iloc[i] == "agitated")
                    recs.append(dict(coin=coin, win=w, day=str(df["timestamp"].iloc[i])[:10], yr=yr, r=r, g20=g20, g5=g5, pos=pos, reg=reg,
                                     fc=float(df["forecast"].iloc[i]) if pd.notna(df["forecast"].iloc[i]) else np.nan))
            d = np.mean(allr)
            for x in recs:
                x["ex"] = x["r"] - d
            rows += recs
        return pd.DataFrame(rows)
    def dt(s, days):
        g = s.groupby(days).sum()
        n = len(g)
        if n < 3: return np.nan
        return s.mean() / (g.std(ddof=1) * np.sqrt(n) / len(s))
    summ = []
    for h in [1, 3, 5, 10, 20]:
        D = build(h)
        R = D[D.reg & D.g20.notna()]
        P = R[R.g20 > 0]
        N = R[R.g20 <= 0]
        sl = stats.linregress(R.g20, R.ex)
        top = R[R.g20 >= R.g20.quantile(0.8)]
        summ.append(dict(h=h, n=len(R), corr_g20=np.corrcoef(R.g20, R.ex)[0, 1], slope_t=sl.slope / sl.stderr,
                         pos_mean=P.ex.mean(), pos_t=dt(P.ex, P.day), neg_mean=N.ex.mean(), neg_t=dt(N.ex, N.day),
                         top20_mean=top.ex.mean(), top20_n=len(top),
                         corr_pos=np.corrcoef(R.dropna(subset=["pos"]).pos, R.dropna(subset=["pos"]).ex)[0, 1],
                         corr_g5=np.corrcoef(R.dropna(subset=["g5"]).g5, R.dropna(subset=["g5"]).ex)[0, 1]))
        if h == 5:
            R5 = R.copy()
    out["by horizon (in regime)"] = pd.DataFrame(summ)
    R5["q"] = pd.qcut(R5.g20, 5, labels=False)
    out["h5 by g20 quintile"] = R5.groupby("q").agg(n=("ex", "size"), g20=("g20", "mean"), ex=("ex", "mean"), tot=("r", "mean"))
    R5p = R5.dropna(subset=["pos"]).copy()
    R5p["pq"] = pd.qcut(R5p.pos, 5, labels=False, duplicates="drop")
    out["h5 by range-position quintile"] = R5p.groupby("pq").agg(n=("ex", "size"), pos=("pos", "mean"), ex=("ex", "mean"), tot=("r", "mean"))
    out["h5 by coin, g20>0"] = R5[R5.g20 > 0].groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"), corr=("ex", lambda s: np.corrcoef(R5.loc[s.index, "g20"], s)[0, 1]))
    out["h5 by year, g20>0"] = R5[R5.g20 > 0].groupby("yr").agg(n=("ex", "size"), ex=("ex", "mean"))
    R5g = R5.dropna(subset=["g5"]).copy()
    R5g["q5"] = pd.qcut(R5g.g5, 5, labels=False)
    out["h5 by 5d-gain quintile"] = R5g.groupby("q5").agg(n=("ex", "size"), g5=("g5", "mean"), ex=("ex", "mean"))
    return out

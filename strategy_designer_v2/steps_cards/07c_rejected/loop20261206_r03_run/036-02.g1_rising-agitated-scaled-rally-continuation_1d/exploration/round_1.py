import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 7, 10]
    # coin drift per horizon on non-overlapping grid of all windows
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    for c, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            cl = df["close"]; rng = (df["high"] - df["low"]) / cl
            base = rng.rolling(30, min_periods=20).mean()
            sc = (cl / cl.shift(3) - 1) / base
            r1 = cl / cl.shift(1) - 1
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=c, win=w, h=h, day=df["timestamp"].iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                                     sc=sc.iloc[i], fc=df["forecast"].iloc[i],
                                     ex=cl.iloc[i + h] / cl.iloc[i] - 1 - drift[(c, h)]))
    R = pd.DataFrame(rows).dropna(subset=["sc", "ex"])
    R["day"] = pd.to_datetime(R["day"]).dt.floor("D")

    def summ(g):
        d = g.groupby("day")["ex"].sum()
        m = g["ex"].mean(); se = np.sqrt(((d - g.groupby("day").size() * m) ** 2).sum()) / len(g) if len(g) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=d.size, mean_pct=100 * m, t=m / se if se else np.nan))

    ra = R[(R.tr == "rising") & (R.ag == "agitated")].copy()
    ra["q"] = ra.groupby("h")["sc"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out = {}
    out["RA by horizon x sc quintile"] = ra.groupby(["h", "q"]).apply(summ)
    ra["pos"] = ra["sc"] > 0
    out["RA by horizon, rally vs not"] = ra.groupby(["h", "pos"]).apply(summ)
    r3 = ra[(ra.h == 3) & ra.pos]
    out["RA h3 rally by coin"] = r3.groupby("coin").apply(summ)
    out["RA h3 rally by year"] = r3.groupby("year").apply(summ)
    r7 = ra[(ra.h == 7) & ra.pos]
    out["RA h7 rally by year"] = r7.groupby("year").apply(summ)
    R["reg"] = R.tr + "_" + R.ag
    R["q"] = R.groupby("h")["sc"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["all regimes h3 top quintile by regime"] = R[(R.h == 3) & (R.q == 4)].groupby("reg").apply(summ)
    out["all regimes h7 top quintile by regime"] = R[(R.h == 7) & (R.q == 4)].groupby("reg").apply(summ)
    sp = {}
    for h in H:
        s = ra[(ra.h == h) & ra.pos]
        sp[h] = stats.spearmanr(s.sc, s.ex)[0] if len(s) > 10 else np.nan
    out["RA rally spearman sc vs ex by h"] = pd.Series(sp)
    return out

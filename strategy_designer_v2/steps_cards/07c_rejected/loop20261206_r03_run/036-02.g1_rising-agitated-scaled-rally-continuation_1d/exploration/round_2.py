import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [3, 5]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for c, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            cl = df["close"]; hi = df["high"]; lo = df["low"]
            rng = (hi - lo) / cl
            base = rng.rolling(30, min_periods=20).mean()
            feats = {}
            for p in [1, 3, 5, 10]:
                feats[f"sc{p}"] = (cl / cl.shift(p) - 1) / base
            feats["brk20"] = cl / cl.rolling(20, min_periods=10).max() - 1
            feats["cloc"] = (cl - lo) / (hi - lo).replace(0, np.nan)
            feats["ma200"] = cl / cl.rolling(200, min_periods=100).mean() - 1
            feats["volx"] = rng / base
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    d = dict(coin=c, h=h, day=df["timestamp"].iloc[i],
                             year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                             tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                             fc=df["forecast"].iloc[i],
                             ex=cl.iloc[i + h] / cl.iloc[i] - 1 - drift[(c, h)])
                    for k, v in feats.items():
                        d[k] = v.iloc[i]
                    rows.append(d)
    R = pd.DataFrame(rows)
    R["day"] = pd.to_datetime(R["day"]).dt.floor("D")

    def summ(g):
        g = g.dropna(subset=["ex"])
        if len(g) < 3:
            return pd.Series(dict(n=len(g), days=np.nan, mean_pct=np.nan, t=np.nan))
        m = g["ex"].mean()
        d = g.groupby("day")["ex"].sum(); k = g.groupby("day").size()
        se = np.sqrt(((d - k * m) ** 2).sum()) / len(g)
        return pd.Series(dict(n=len(g), days=d.size, mean_pct=100 * m, t=m / se if se else np.nan))

    ra = R[(R.tr == "rising") & (R.ag == "agitated")].copy()
    out = {}
    for f in ["sc1", "sc5", "sc10", "brk20", "cloc", "ma200", "volx", "fc"]:
        x = ra.dropna(subset=[f]).copy()
        x["q"] = x.groupby("h")[f].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))
        out[f"RA quintiles of {f}"] = x.groupby(["h", "q"]).apply(summ)
    r3 = ra[(ra.h == 3) & (ra.sc3 > 0)].dropna(subset=["sc3"])
    out["RA h3 rally, excl 2017"] = summ(r3[r3.year != 2017])
    out["RA h3 rally with brk20==0 vs not"] = r3.groupby(r3.brk20 > -0.02).apply(summ)
    sp = {}
    for f in ["sc1", "sc3", "sc5", "sc10", "brk20", "cloc", "ma200", "volx", "fc"]:
        for h in H:
            s = ra[ra.h == h].dropna(subset=[f, "ex"])
            sp[f"{f}_h{h}"] = stats.spearmanr(s[f], s.ex)[0]
    out["RA spearman all bars"] = pd.Series(sp)
    return out

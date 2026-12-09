import numpy as np, pandas as pd
from scipy import stats

def tclust(g, col="ex"):
    x = g.dropna(subset=[col])
    if len(x) < 3: return pd.Series({"n": len(x), "days": x["day"].nunique() if len(x) else 0, "mean%": np.nan, "t": np.nan})
    dm = x[col] - x[col].mean()
    s = dm.groupby(x["day"]).sum()
    D = len(s)
    se = np.sqrt((s**2).sum() * D/(D-1)) / len(x) if D > 1 else np.nan
    return pd.Series({"n": len(x), "days": D, "mean%": 100*x[col].mean(), "t": x[col].mean()/se if se and se > 0 else np.nan})

def explore(data):
    out = {}
    rows = []; daily = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float); n = len(b)
            hi = b["high"].values.astype(float); lo = b["low"].values.astype(float)
            tr = b["regime_trend"].values; ag = b["regime_agitation"].values
            prev = np.array([None]*n, dtype=object); last = None
            chop_age = np.full(n, np.nan); run = 0
            for i in range(n):
                if tr[i] == "choppy":
                    run += 1; chop_age[i] = run
                else:
                    run = 0
                    if tr[i] in ("rising", "falling"): last = tr[i]
                prev[i] = last
            lr = np.log(c)
            for H in (5, 10):
                for i in range(0, n - H, H):
                    rows.append(dict(H=H, coin=coin, w=w, trend=tr[i], agit=ag[i], prev=prev[i],
                                     chop_age=chop_age[i], fwd=c[i+H]/c[i]-1,
                                     past10=c[i]/c[i-10]-1 if i >= 10 else np.nan,
                                     past30=c[i]/c[i-30]-1 if i >= 30 else np.nan,
                                     pos20=(c[i]-lo[max(0,i-19):i+1].min())/(hi[max(0,i-19):i+1].max()-lo[max(0,i-19):i+1].min()+1e-12) if i >= 19 else np.nan,
                                     vol20=np.std(np.diff(lr[i-20:i+1])) if i >= 20 else np.nan,
                                     day=str(b["timestamp"].iloc[i])[:10]))
            r = pd.Series(c).shift(-1)/pd.Series(c) - 1
            daily.append(pd.DataFrame({"coin": coin, "trend": tr, "agit": ag, "r": r.values,
                                       "r1": (pd.Series(c)/pd.Series(c).shift(1)-1).values,
                                       "day": [str(t)[:10] for t in b["timestamp"]]}))
    d = pd.DataFrame(rows)
    d["ex"] = d["fwd"] - d.groupby(["H", "coin"])["fwd"].transform("mean")
    for H in (5, 10):
        x = d[d.H == H]
        out[f"H{H} trend x agit (clustered)"] = x.groupby(["trend", "agit"]).apply(tclust)
        ch = x[x.trend == "choppy"].copy()
        out[f"H{H} choppy by previous trend"] = ch.groupby(["prev", "agit"]).apply(tclust)
        ch["ageb"] = pd.cut(ch["chop_age"], [0, 10, 20, 40, 1000])
        out[f"H{H} choppy by age"] = ch.groupby("ageb").apply(tclust)
        for v in ("past10", "past30", "pos20", "vol20"):
            cc = ch.dropna(subset=[v]).copy()
            cc["q"] = pd.qcut(cc[v], 3, labels=["low", "mid", "high"])
            out[f"H{H} choppy by {v}"] = cc.groupby("q").apply(tclust)
        out[f"H{H} choppy coins"] = ch.groupby("coin").apply(tclust)
        out[f"H{H} choppy windows"] = ch.groupby("w").apply(tclust)
    dd = pd.concat(daily).dropna(subset=["r", "r1"])
    dd["ex"] = dd["r"] - dd.groupby("coin")["r"].transform("mean")
    ch = dd[dd.trend == "choppy"].copy()
    ch["q"] = pd.qcut(ch["r1"], 5, labels=False)
    out["choppy next-day by today's return quintile"] = ch.groupby("q").apply(tclust)
    return out

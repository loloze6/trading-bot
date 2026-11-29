import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(c)
            hi30 = pd.Series(c).rolling(30, min_periods=1).max().values
            dist = c / hi30 - 1
            fc = df.get("debug_info.components.dist_high.post_pipeline_value")
            reg = df["regime"].values
            for h in [1, 3, 5, 10, 20]:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                                     ret=c[i+h]/c[i]-1, dist=dist[i], choppy=(reg[i] == "unknown"),
                                     fc=(fc.iloc[i] if fc is not None else np.nan),
                                     day=pd.Timestamp(df["timestamp"].iloc[i]).normalize()))
    R = pd.DataFrame(rows)
    R["drift"] = R.groupby(["coin", "h"])["ret"].transform("mean")
    R["ex"] = R["ret"] - R["drift"]
    out = {}
    # horizon: in choppy, slope of ex on dist, and corr
    hz = []
    for h, g in R[R.choppy].groupby("h"):
        g = g.dropna(subset=["dist"])
        sl = stats.linregress(g["dist"], g["ex"])
        hz.append(dict(h=h, n=len(g), slope=sl.slope, t=sl.slope/sl.stderr))
    out["choppy_slope_by_horizon"] = pd.DataFrame(hz)
    hz = []
    for h, g in R[~R.choppy].groupby("h"):
        g = g.dropna(subset=["dist"])
        sl = stats.linregress(g["dist"], g["ex"])
        hz.append(dict(h=h, n=len(g), slope=sl.slope, t=sl.slope/sl.stderr))
    out["nonchoppy_slope_by_horizon"] = pd.DataFrame(hz)
    g5 = R[(R.h == 5) & R.choppy].copy()
    g5["q"] = pd.qcut(g5["dist"].rank(method="first"), 5, labels=False)
    out["choppy5_by_dist_quintile"] = g5.groupby("q").agg(n=("ex", "size"), dist=("dist", "mean"), ex=("ex", "mean"),
        ret=("ret", "mean"), t=("ex", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    def sl(g):
        if len(g) < 15: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        s = stats.linregress(g["dist"], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope/s.stderr, ex=g["ex"].mean()))
    out["choppy5_by_coin"] = g5.groupby("coin").apply(sl)
    out["choppy5_by_year"] = g5.groupby("year").apply(sl)
    nc = R[(R.h == 5) & ~R.choppy].copy()
    nc["q"] = pd.qcut(nc["dist"].rank(method="first"), 5, labels=False)
    out["nonchoppy5_by_dist_quintile"] = nc.groupby("q").agg(n=("ex", "size"), dist=("dist", "mean"), ex=("ex", "mean"))
    return out

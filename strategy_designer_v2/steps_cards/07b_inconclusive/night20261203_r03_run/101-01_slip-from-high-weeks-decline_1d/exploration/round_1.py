import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [5, 10, 20, 30]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            hi = c.rolling(20, min_periods=20).max()
            vol = c.pct_change().rolling(30, min_periods=30).std()
            slip = (c - hi) / hi / vol
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            for h in H:
                for i in range(0, len(df) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, year=yr[i], day=day[i],
                                     rc=bool(rc[i]), fc=df["forecast"].iloc[i], slip=slip.iloc[i],
                                     ret=c.iloc[i + h] / c.iloc[i] - 1,
                                     adj=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]))
    R = pd.DataFrame(rows)
    out = {}
    def reg(g):
        g = g.dropna(subset=["slip", "adj"])
        if len(g) < 8:
            return pd.Series(dict(n=len(g)))
        x = -g["slip"].values
        s = stats.linregress(x, g["adj"].values)
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr, mean_adj=g["adj"].mean(),
                              t_mean=stats.ttest_1samp(g["adj"], 0).statistic, mean_ret=g["ret"].mean()))
    rcR = R[R.rc]
    out["rc by horizon (slope adj on -slip)"] = rcR.groupby("h").apply(reg)
    out["not rc by horizon"] = R[~R.rc].groupby("h").apply(reg)
    r20 = rcR[rcR.h == 20].copy()
    r20["bin"] = pd.cut(-r20["slip"], [-0.01, 0.01, 1, 2, 3, 50])
    out["rc h20 by slip bin"] = r20.groupby("bin").agg(n=("adj", "size"), mean_adj=("adj", "mean"), mean_ret=("ret", "mean"))
    r10 = rcR[rcR.h == 10].copy()
    r10["bin"] = pd.cut(-r10["slip"], [-0.01, 0.01, 1, 2, 3, 50])
    out["rc h10 by slip bin"] = r10.groupby("bin").agg(n=("adj", "size"), mean_adj=("adj", "mean"), mean_ret=("ret", "mean"))
    out["rc h20 by coin"] = r20.groupby("coin").apply(reg)
    out["rc h20 by year"] = r20.groupby("year").apply(reg)
    out["rc h10 by coin"] = r10.groupby("coin").apply(reg)
    out["rc h10 by year"] = r10.groupby("year").apply(reg)
    # trades
    tr = []
    for coin, ws in data["trades"].items():
        for w, t in ws.items():
            if len(t):
                tr.append(t.assign(coin=coin))
    if tr:
        T = pd.concat(tr)
        out["trades by coin"] = T.groupby("coin").agg(n=("net_profit_loss_percent", "size"),
                                                     mean_net=("net_profit_loss_percent", "mean"),
                                                     mean_days=("duration_minutes", lambda x: x.mean() / 1440))
    return out

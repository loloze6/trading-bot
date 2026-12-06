import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 2 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; hi = df["high"]; lo = df["low"]; op = df["open"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            rng = (hi - lo) / c
            width = rng / sd20
            ret20 = c / c.shift(20) - 1
            clv = (c - lo) / (hi - lo).replace(0, np.nan)
            ts = pd.to_datetime(df["timestamp"])
            n = len(df)
            for i in range(n):
                rec = dict(coin=coin, w=w, pos=i, width=width.iloc[i], r1=r1.iloc[i],
                           ret20=ret20.iloc[i], clv=clv.iloc[i],
                           trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                           year=ts.iloc[i].year, day=ts.iloc[i].normalize())
                for h in H:
                    rec[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    for h in H:
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(lambda k: drift[(k, h)])
        d[f"s{h}"] = d[f"x{h}"] / d["coin"].map(lambda k: usual[(k, h)])
    ra = d[(d.trend == "rising") & (d.agit == "agitated") & d.width.notna()].copy()
    ra["wq"] = ra.groupby("coin")["width"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["narrow", "mid", "wide"]))
    out = {}
    out["n rising agitated bars by coin"] = ra.groupby("coin").size()
    # by horizon, non-overlapping grid, width tercile
    tab = []
    for h in H:
        g = ra[ra.pos % h == 0]
        for q, gg in g.groupby("wq"):
            x = gg[f"x{h}"].dropna()
            tab.append(dict(h=h, wq=q, n=len(x), mean_x=x.mean(), t=x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan, mean_tot=gg[f"f{h}"].mean()))
        x = g[f"x{h}"].dropna(); w_ = g.loc[x.index, "width"]
        sl = stats.linregress(w_, x)
        tab.append(dict(h=h, wq="slope_on_width", n=len(x), mean_x=sl.slope, t=sl.slope / sl.stderr, mean_tot=np.nan))
    out["excess by horizon and width tercile (grid)"] = pd.DataFrame(tab)
    # every bar (overlapping, info) at h=10: up vs down day, wide vs narrow
    g = ra[ra.pos % 10 == 0].copy()
    g["updown"] = np.where(g.r1 > 0, "up", "down")
    g["clvq"] = pd.cut(g.clv, [-0.01, 0.33, 0.67, 1.01], labels=["low", "midc", "high"])
    out["x10 by width x updown (grid)"] = g.groupby(["wq", "updown"])["x10"].agg(["count", "mean"])
    out["x10 by width x close location (grid)"] = g.groupby(["wq", "clvq"])["x10"].agg(["count", "mean"])
    g5 = ra[ra.pos % 5 == 0].copy(); g5["updown"] = np.where(g5.r1 > 0, "up", "down")
    out["x5 by width x updown (grid5)"] = g5.groupby(["wq", "updown"])["x5"].agg(["count", "mean"])
    out["x10 by coin x width"] = g.groupby(["coin", "wq"])["x10"].agg(["count", "mean"]).unstack()
    out["x10 by year x width"] = g.groupby(["year", "wq"])["x10"].agg(["count", "mean"]).unstack()
    g3 = ra[ra.pos % 3 == 0].copy(); g3["updown"] = np.where(g3.r1 > 0, "up", "down")
    out["x3 by width x updown (grid3)"] = g3.groupby(["wq", "updown"])["x3"].agg(["count", "mean"])
    # ret20 condition
    g["r20pos"] = g.ret20 > 0
    out["x10 by ret20>0 x width"] = g.groupby(["r20pos", "wq"])["x10"].agg(["count", "mean"]).unstack()
    out["drift and usual 10"] = pd.DataFrame({"drift10": {k[0]: v for k, v in drift.items() if k[1] == 10}, "usual10": {k[0]: v for k, v in usual.items() if k[1] == 10}})
    return out

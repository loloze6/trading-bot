import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H_list = [1, 3, 7, 14]
    # coin mean returns per horizon over all windows (non-overlapping grid)
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            f = df["forecast"].values
            fr = df["funding_rate"].values if "funding_rate" in df else np.full(len(df), np.nan)
            raw = df.get("debug_info.components.funding_gap.last_history_value", pd.Series(np.nan, index=df.index)).values
            tr = df["regime_trend"].values; ag = df["regime_agitation"].values
            ts = pd.to_datetime(df["timestamp"])
            for H in H_list:
                for i in range(0, len(df) - H, H):
                    rows.append(dict(coin=coin, win=w, H=H, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                     f=f[i], ret=c[i+H]/c[i]-1, trend=tr[i], agit=ag[i], fund=fr[i], raw=raw[i]))
    d = pd.DataFrame(rows)
    d["mu"] = d.groupby(["coin","H"])["ret"].transform("mean")
    d["ex"] = d["ret"] - d["mu"]
    d["dirx"] = np.sign(d["f"]) * d["ex"]

    def slope_t(g):
        g = g.dropna(subset=["f","ex"])
        g = g[g["f"] != 0]
        if len(g) < 20 or g["f"].std() == 0: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, dirx_mean=np.nan))
        X = g["f"] - g["f"].mean(); y = g["ex"] - g["ex"].mean()
        b = (X*y).sum()/(X**2).sum()
        e = y - b*X
        s = (X*e).groupby(g["day"]).sum()
        G = len(s)
        se = np.sqrt((s**2).sum()*G/(G-1)) / (X**2).sum()
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), slope=b, t=b/se, dirx_mean=g["dirx"].mean()))

    out = {}
    out["by horizon"] = d.groupby("H").apply(slope_t)
    d7 = d[d.H == 7].copy()
    out["H7 by coin"] = d7.groupby("coin").apply(slope_t)
    out["H7 by window"] = d7.groupby("win").apply(slope_t)
    out["H7 by year"] = d7.groupby("year").apply(slope_t)
    out["H7 by trend"] = d7.groupby("trend").apply(slope_t)
    out["H7 by agitation"] = d7.groupby("agit").apply(slope_t)
    d7["side"] = np.where(d7.f > 0, "long(f>0)", np.where(d7.f < 0, "short(f<0)", "flat"))
    out["H7 by side"] = d7.groupby("side").apply(slope_t)
    q = d7[d7.f != 0].copy()
    q["fbin"] = pd.qcut(q["f"], 5, labels=False, duplicates="drop")
    out["H7 by forecast quintile"] = q.groupby("fbin").agg(n=("ex","size"), f_mean=("f","mean"), ex_mean=("ex","mean"),
                                                          ex_t=("ex", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    q["absbin"] = pd.qcut(q["f"].abs(), 3, labels=False, duplicates="drop")
    out["H7 by |forecast| tercile"] = q.groupby("absbin").apply(slope_t)
    out["H14 by trend"] = d[d.H == 14].groupby("trend").apply(slope_t)
    return out

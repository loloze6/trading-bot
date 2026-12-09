import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H_list = [7, 14, 28]
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        for H in H_list:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(rs) if rs else np.nan
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            ls = b.get("debug_info.components.loss_spread.last_history_value")
            ds = b.get("debug_info.components.down_share.last_history_value")
            for H in H_list:
                for i in range(0, n - H, 14 if H == 14 else H):
                    f = b["forecast"].iloc[i]
                    if not (f < 0):
                        continue
                    r = c[i + H] / c[i] - 1
                    ret28 = c[i] / c[i - 28] - 1 if i >= 28 else np.nan
                    rows.append(dict(coin=coin, w=w, H=H, i=i, ts=b["timestamp"].iloc[i],
                                     f=abs(f), ex=-(r - drift[(coin, H)]), tot=-r,
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     ls=ls.iloc[i] if ls is not None else np.nan,
                                     ds=ds.iloc[i] if ds is not None else np.nan,
                                     ret28=ret28,
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")

    def tday(g):
        s = g.groupby("day")["ex"].sum()
        D = len(s)
        if D < 3:
            return pd.Series(dict(n=len(g), days=D, mean=g["ex"].mean(), t=np.nan))
        N = len(g)
        m = g["ex"].mean()
        dev = g.assign(dv=g["ex"] - m).groupby("day")["dv"].sum()
        se = np.sqrt((dev ** 2).sum() * D / (D - 1)) / N
        return pd.Series(dict(n=N, days=D, mean=m, t=m / se, tot=g["tot"].mean()))

    out = {}
    out["by horizon"] = d.groupby("H").apply(tday)
    d14 = d[d.H == 14].copy()
    out["14d by trend"] = d14.groupby("trend").apply(tday)
    out["14d by agitation"] = d14.groupby("agit").apply(tday)
    out["14d by trend+agit"] = d14.groupby(["trend", "agit"]).apply(tday)
    out["14d by coin"] = d14.groupby("coin").apply(tday)
    out["14d by year"] = d14.groupby("year").apply(tday)
    d14["fq"] = pd.qcut(d14["f"], 4, labels=False, duplicates="drop")
    out["14d by |forecast| quartile"] = d14.groupby("fq").apply(tday)
    d14["dsq"] = pd.qcut(d14["ds"].rank(method="first"), 4, labels=False)
    out["14d by down-share raw quartile (low=more down days)"] = d14.groupby("dsq").apply(tday)
    d14["lsq"] = pd.qcut(d14["ls"].rank(method="first"), 4, labels=False)
    out["14d by loss-spread raw quartile"] = d14.groupby("lsq").apply(tday)
    d14["rq"] = pd.qcut(d14["ret28"].rank(method="first"), 4, labels=False)
    out["14d by ret28 quartile (0=deepest fall)"] = d14.groupby("rq").apply(tday)
    out["corr ex vs f, ls, ds, ret28 (14d)"] = d14[["ex", "f", "ls", "ds", "ret28"]].corr(method="spearman")["ex"]
    return out

import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            lr = np.r_[np.nan, np.diff(np.log(c))]
            for h in (5, 14, 28):
                pass
            for t in range(n):
                rec = {"coin": coin, "win": w, "pos": t,
                       "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t],
                       "fc": b["forecast"].iloc[t]}
                if t >= 28:
                    seg = lr[t-27:t+1]
                    net = np.nansum(seg)
                    rec["ret28"] = np.exp(net) - 1
                    s = np.sort(seg)
                    top3 = s[-3:][s[-3:] > 0].sum()
                    bot3 = s[:3][s[:3] < 0].sum()
                    rec["upshare"] = min(top3 / net, 1.0) if net > 0 else np.nan
                    rec["dnshare"] = min(bot3 / net, 1.0) if net < 0 else np.nan
                for h in (5, 14, 28):
                    rec[f"f{h}"] = c[t+h]/c[t]-1 if t+h < n else np.nan
                    rec[f"g{h}"] = (t % h == 0)
                rows.append(rec)
    df = pd.DataFrame(rows)
    out = {}
    # normal drift per coin per horizon on grid
    for h in (5, 14, 28):
        d = df[df[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        df[f"u{h}"] = df[f"f{h}"] - df["coin"].map(d)
    def tstat(x):
        x = x.dropna(); 
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan})
    res = {}
    for h in (5, 14, 28):
        g = df[df[f"g{h}"] & df["ret28"].notna()].copy()
        up = g[g["ret28"] > 0].copy()
        up["q"] = pd.qcut(up["upshare"].rank(method="first"), 3, labels=["smooth", "mid", "jumpy"])
        r = up.groupby("q")[f"u{h}"].apply(tstat).unstack()
        r.index = [f"up_h{h}_{i}" for i in r.index]
        dn = g[g["ret28"] < 0].copy()
        dn["q"] = pd.qcut(dn["dnshare"].rank(method="first"), 3, labels=["smooth", "mid", "jumpy"])
        r2 = dn.groupby("q")[f"u{h}"].apply(tstat).unstack()
        r2.index = [f"dn_h{h}_{i}" for i in r2.index]
        res[h] = pd.concat([r, r2])
    out["unusual move by share tercile (sign raw, up=after rise)"] = pd.concat(res.values())
    g = df[df["g14"] & (df["ret28"] > 0)].copy()
    out["after rise h14 by trend"] = g.groupby("trend")["u14"].apply(tstat).unstack()
    out["after rise h14 by agit"] = g.groupby("agit")["u14"].apply(tstat).unstack()
    out["after rise h14 by coin"] = g.groupby("coin")["u14"].apply(tstat).unstack()
    g["rq"] = pd.qcut(g["ret28"].rank(method="first"), 4, labels=["r1", "r2", "r3", "r4"])
    out["after rise h14 by rise size quartile"] = g.groupby("rq")["u14"].apply(tstat).unstack()
    g["sq"] = pd.qcut(g["upshare"].rank(method="first"), 2, labels=["smooth", "jumpy"])
    out["after rise h14 rise-size x share"] = g.groupby(["rq", "sq"])["u14"].mean().unstack()
    a = df[df["g14"] & df["ret28"].notna()]
    out["corr ret28 vs u14 (spearman)"] = pd.Series(stats.spearmanr(a["ret28"], a["u14"], nan_policy="omit"))
    out["after rise h14 smooth tercile by trend"] = None
    up = g.copy()
    up["t3"] = pd.qcut(up["upshare"].rank(method="first"), 3, labels=["smooth", "mid", "jumpy"])
    out["after rise h14 share tercile by trend"] = up.groupby(["trend", "t3"])["u14"].mean().unstack()
    del out["after rise h14 smooth tercile by trend"]
    return out

import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            v = b["volume"].astype(float)
            m_last = v.rolling(30).mean()
            m_prev = v.shift(30).rolling(30).mean()
            lr = np.log(m_last / m_prev)
            # 7-day volume vs 30 too
            lr7 = np.log(v.rolling(7).mean() / v.shift(7).rolling(30).mean())
            ret30 = b["close"] / b["close"].shift(30) - 1
            n = len(b)
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            for h in [1, 3, 5, 10, 20]:
                fwd = b["close"].shift(-h) / b["close"] - 1
                for i in range(0, n, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     lr=lr.iloc[i], lr7=lr7.iloc[i], ret30=ret30.iloc[i],
                                     fwd=fwd.iloc[i], ra=bool(ra.iloc[i]),
                                     fc=b["forecast"].iloc[i]))
    df = pd.DataFrame(rows)
    df = df.dropna(subset=["fwd"])
    # drift per coin per h over all windows
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    out = {}
    d = df[df.ra].dropna(subset=["lr"])
    # slope of excess on lr per horizon (negative slope = idea)
    res = []
    for h, g in d.groupby("h"):
        s = stats.linregress(g["lr"], g["ex"])
        q = pd.qcut(g["lr"], 5, labels=False)
        qm = g.groupby(q)["ex"].mean()
        res.append(dict(h=h, n=len(g), slope=s.slope, t=s.slope / s.stderr,
                        q1=qm.iloc[0], q3=qm.iloc[2], q5=qm.iloc[4],
                        mean_fwd=g["fwd"].mean(), mean_ex=g["ex"].mean(),
                        t_ex=g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g)))))
    out["ra_by_h"] = pd.DataFrame(res)
    # lr7 short window
    res = []
    for h, g in d.dropna(subset=["lr7"]).groupby("h"):
        s = stats.linregress(g["lr7"], g["ex"])
        res.append(dict(h=h, n=len(g), slope=s.slope, t=s.slope / s.stderr))
    out["ra_lr7_by_h"] = pd.DataFrame(res)
    # ret30 as situation (extension) in RA
    res = []
    for h, g in d.dropna(subset=["ret30"]).groupby("h"):
        s = stats.linregress(g["ret30"], g["ex"])
        res.append(dict(h=h, n=len(g), slope=s.slope, t=s.slope / s.stderr))
    out["ra_ret30_by_h"] = pd.DataFrame(res)
    # by coin, h=5 and 10
    res = []
    for (h, c), g in d[d.h.isin([5, 10])].groupby(["h", "coin"]):
        if len(g) > 10:
            s = stats.linregress(g["lr"], g["ex"])
            res.append(dict(h=h, coin=c, n=len(g), slope=s.slope, t=s.slope / s.stderr,
                            mean_ex=g["ex"].mean()))
    out["ra_by_coin"] = pd.DataFrame(res)
    res = []
    for (h, y), g in d[d.h.isin([5, 10])].groupby(["h", "year"]):
        if len(g) > 10:
            s = stats.linregress(g["lr"], g["ex"])
            res.append(dict(h=h, year=y, n=len(g), slope=s.slope, t=s.slope / s.stderr,
                            mean_ex=g["ex"].mean()))
    out["ra_by_year"] = pd.DataFrame(res)
    # grown vs shrunk side, all regimes compared
    res = []
    for (h, ra), g in df.dropna(subset=["lr"]).groupby(["h", "ra"]):
        up = g[g.lr > 0]["ex"]; dn = g[g.lr <= 0]["ex"]
        s = stats.linregress(g["lr"], g["ex"])
        res.append(dict(h=h, ra=ra, n=len(g), slope=s.slope, t=s.slope / s.stderr,
                        ex_grown=up.mean(), n_grown=len(up), ex_shrunk=dn.mean(), n_shrunk=len(dn),
                        welch_t=stats.ttest_ind(up, dn, equal_var=False).statistic))
    out["ra_vs_rest"] = pd.DataFrame(res)
    return out

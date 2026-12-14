def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            rets.append(c[1:] / c[:-1] - 1)
        drift[coin] = np.concatenate(rets).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            r = c.pct_change()
            z = r / r.rolling(20).std()
            vr = v / v.rolling(20).mean()
            ca = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            n = len(b)
            for t in range(n - 1):
                if not ca.iloc[t] or not (z.iloc[t] >= 1.0):
                    continue
                rows.append(dict(coin=coin, win=w, day=day.iloc[t], z=z.iloc[t], vr=vr.iloc[t],
                                 x1=-(c.iloc[t+1]/c.iloc[t]-1) + drift[coin],
                                 x2=(-(c.iloc[t+2]/c.iloc[t]-1) + 2*drift[coin]) if t+2 < n else np.nan))
    d = pd.DataFrame(rows).dropna(subset=["vr"])
    out = {}
    def tday(s, days):
        g = (s - s.mean()).groupby(days).sum()
        se = np.sqrt((g**2).sum()) / len(s)
        return s.mean() / se
    summ = {}
    for th in (1.0, 1.5, 2.0):
        e = d[d["z"] >= th]
        med = e["vr"].median()
        hv = e[e["vr"] > med]["x1"]; lv = e[e["vr"] <= med]["x1"]
        summ[f"z>={th}"] = dict(n=len(e), days=e["day"].nunique(), mean_x1=e["x1"].mean(),
                               t_x1=tday(e["x1"], e["day"]), heavy=hv.mean(), light=lv.mean(),
                               welch_t=stats.ttest_ind(hv, lv, equal_var=False).statistic,
                               corr_vr_x1=e[["vr","x1"]].corr().iloc[0,1],
                               corr_zvr_x1=np.corrcoef(e["z"]*e["vr"], e["x1"])[0,1])
    out["by spike threshold"] = pd.DataFrame(summ).T
    e = d[d["z"] >= 1.0].copy()
    e["vq"] = pd.qcut(e["vr"], 4, labels=["q1 light","q2","q3","q4 heavy"])
    out["z>=1 by volume quartile"] = e.groupby("vq")[["x1","x2"]].agg(["count","mean"])
    e["vb"] = pd.cut(e["vr"], [0, 1, 1.5, 2, 100])
    out["z>=1 by volume ratio band"] = e.groupby("vb")["x1"].agg(["count","mean"])
    out["z>=1 by coin heavy half"] = e[e["vr"] > e["vr"].median()].groupby("coin")["x1"].agg(["count","mean"])
    return out

import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            # age of falling state inside the window (censored if window starts falling)
            age = np.full(n, np.nan); cens = np.zeros(n, bool)
            run = 0; startcens = tr[0] == "falling"
            for i in range(n):
                if tr[i] == "falling":
                    run += 1
                    age[i] = run
                    cens[i] = startcens
                else:
                    run = 0; startcens = False
            for i in range(0, n - H, H):
                past = c[i] / c[i-10] - 1 if i >= 10 else np.nan
                past30 = c[i] / c[i-30] - 1 if i >= 30 else np.nan
                rows.append(dict(coin=coin, w=w, trend=tr[i], agit=ag[i], age=age[i], cens=cens[i],
                                 fwd=c[i+H]/c[i]-1, past=past, past30=past30,
                                 day=str(b["timestamp"].iloc[i])[:10],
                                 fc=b["forecast"].iloc[i]))
    d = pd.DataFrame(rows)
    d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
    def summ(g):
        x = g["ex"].dropna()
        return pd.Series({"n": len(x), "mean_ex%": 100*x.mean(),
                          "t": x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan,
                          "up%": 100*(g["fwd"] > 0).mean()})
    out = {}
    out["by trend x agitation"] = d.groupby(["trend", "agit"]).apply(summ)
    f = d[d.trend == "falling"].copy()
    f["agebin"] = pd.cut(f["age"], [0, 20, 40, 80, 160, 2000])
    out["falling by age (uncensored)"] = f[~f.cens].groupby("agebin").apply(summ)
    out["falling by age (all)"] = f.groupby("agebin").apply(summ)
    f["pastq"] = pd.qcut(f["past"], 3, labels=["low", "mid", "high"])
    out["falling by past10 tercile"] = f.groupby("pastq").apply(summ)
    f["past30q"] = pd.qcut(f["past30"], 3, labels=["low", "mid", "high"])
    out["falling by past30 tercile"] = f.groupby("past30q").apply(summ)
    out["falling past10 x agit"] = f.groupby(["agit", "pastq"]).apply(summ)
    out["falling past30 x agit"] = f.groupby(["agit", "past30q"]).apply(summ)
    a = d.dropna(subset=["past"]).copy()
    a["pastq"] = pd.qcut(a["past"], 3, labels=["low", "mid", "high"])
    out["all regimes trend x past10"] = a.groupby(["trend", "pastq"]).apply(summ)
    # correlation in falling: past and fwd
    ff = f.dropna(subset=["past", "ex"])
    out["falling corr past10 fwd"] = float(stats.spearmanr(ff["past"], ff["ex"])[0])
    ff = f.dropna(subset=["past30", "ex"])
    out["falling corr past30 fwd"] = float(stats.spearmanr(ff["past30"], ff["ex"])[0])
    # daily: weekday in falling
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            r = b["close"].shift(-1) / b["close"] - 1
            dd.append(pd.DataFrame({"coin": coin, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                                    "wd": pd.to_datetime(b["timestamp"]).dt.dayofweek, "r": r,
                                    "r1": b["close"]/b["close"].shift(1)-1}))
    dd = pd.concat(dd).dropna()
    dd["ex"] = dd["r"] - dd.groupby("coin")["r"].transform("mean")
    g = dd[dd.trend == "falling"]
    out["falling next-day by weekday"] = g.groupby("wd")["ex"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    g = g.copy(); g["r1q"] = pd.qcut(g["r1"], 5, labels=False)
    out["falling next-day by today's return quintile"] = g.groupby(["agit", "r1q"])["ex"].agg(["count", "mean", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))])
    # book on falling days by agitation
    out["coin counts falling grid"] = f.groupby("coin").size()
    return out

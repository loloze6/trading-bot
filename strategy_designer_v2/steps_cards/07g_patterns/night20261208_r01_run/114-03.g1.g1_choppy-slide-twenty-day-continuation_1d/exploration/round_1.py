def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            tr = b["regime_trend"].values
            ag = b["regime_agitation"].values
            # age of current trend state within window
            age = np.zeros(n)
            for i in range(n):
                age[i] = age[i-1] + 1 if i > 0 and tr[i] == tr[i-1] else 1
            # previous different trend state within window
            prev = [None]*n
            last_other = None
            for i in range(n):
                if i > 0 and tr[i] != tr[i-1]:
                    last_other = tr[i-1]
                prev[i] = last_other
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n - H, H):
                fwd = c[i+H]/c[i]-1
                p20 = c[i]/c[i-20]-1 if i >= 20 else np.nan
                p5 = c[i]/c[i-5]-1 if i >= 5 else np.nan
                r1 = c[i]/c[i-1]-1 if i >= 1 else np.nan
                vol = np.std(np.diff(np.log(c[max(0,i-30):i+1]))) if i >= 10 else np.nan
                rows.append(dict(coin=coin, w=w, day=ts[i].normalize(), fwd=fwd, p20=p20, p5=p5, r1=r1,
                                 vol=vol, trend=tr[i], agit=ag[i], age=age[i], prev=prev[i],
                                 pos=float(b["postRebalance_current_allocation"].iloc[i]),
                                 wd=ts[i].dayofweek))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["usual"] = df.groupby("coin")["fwd"].transform("std")
    df["s"] = df["ex"]/df["usual"]
    def summ(g):
        d = g.groupby("day")["s"].sum()
        t = d.mean()/(d.std(ddof=1)/np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(d), mean_ex=g["ex"].mean(), mean_fwd=g["fwd"].mean(), strength=g["s"].mean(), t=t))
    out = {}
    out["by_regime"] = df.groupby(["trend", "agit"]).apply(summ)
    df["p20q"] = pd.qcut(df["p20"], 5, labels=False)
    out["p20_quint_all"] = df.groupby("p20q").apply(summ)
    ch = df[df.trend == "choppy"]
    out["choppy_p20_quint"] = ch.groupby(pd.qcut(ch["p20"], 4, labels=False)).apply(summ)
    out["choppy_by_prev_state"] = ch.groupby("prev").apply(summ)
    out["choppy_by_agit"] = ch.groupby("agit").apply(summ)
    fa = df[df.trend == "falling"].copy()
    fa["ageb"] = pd.cut(fa["age"], [0, 20, 40, 80, 160, 10000])
    out["falling_by_age"] = fa.groupby("ageb").apply(summ)
    ri = df[df.trend == "rising"].copy()
    ri["ageb"] = pd.cut(ri["age"], [0, 20, 40, 80, 160, 10000])
    out["rising_by_age"] = ri.groupby("ageb").apply(summ)
    df["volq"] = pd.qcut(df["vol"], 5, labels=False)
    out["by_vol_quint"] = df.groupby("volq").apply(summ)
    df["p5q"] = pd.qcut(df["p5"], 5, labels=False)
    out["p5_quint"] = df.groupby("p5q").apply(summ)
    # choppy x p20 sign x agit
    ch2 = ch.copy(); ch2["sign"] = np.sign(ch2["p20"])
    out["choppy_agit_sign"] = ch2.groupby(["agit", "sign"]).apply(summ)
    # book daily returns, choppy days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, w=w))
    D = pd.concat(dd)
    out["book_coin_daily_corr"] = float(D[["book_return", "coin_return"]].corr().iloc[0, 1])
    return out

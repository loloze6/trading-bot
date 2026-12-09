def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            tr = b["regime_trend"].values
            n = len(b)
            # age of falling state within window (censored if started at window start)
            age = np.full(n, np.nan); cens = np.zeros(n, bool)
            run = 0; started_at_edge = False
            for i in range(n):
                if tr[i] == "falling":
                    if run == 0:
                        started_at_edge = (i == 0)
                    run += 1
                    age[i] = run; cens[i] = started_at_edge
                else:
                    run = 0
            r5 = pd.Series(c).pct_change(5).values
            r20 = pd.Series(c).pct_change(20).values
            for h in (3, 5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     fwd=c[i + h] / c[i] - 1, fall=tr[i] == "falling",
                                     age=age[i], cens=cens[i], r5=r5[i], r20=r20[i],
                                     ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    md = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(md, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]

    def tday(s, d):
        g = s.groupby(d).sum(); m = s.mean(); n = len(s)
        dev = (s - m).groupby(d).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return m / se if se > 0 else np.nan

    def summ(g):
        return pd.Series(dict(n=len(g), mean_fwd=g["fwd"].mean(), mean_ex=g["ex"].mean(),
                              t_ex=tday(g["ex"], g["day"]), up=(g["fwd"] > 0).mean()))
    f = df[df.fall & df.r5.notna()].copy()
    f["ageb"] = pd.cut(f["age"], [0, 20, 40, 80, 160, 1e4], labels=["1-20", "21-40", "41-80", "81-160", ">160"])
    f["r5b"] = np.where(f["r5"] > 0, "rose5", "fell5")
    out = {}
    out["fall_by_h_r5side"] = f.groupby(["h", "r5b"]).apply(summ)
    out["fall_h10_age"] = f[f.h == 10].groupby(["ageb", "r5b"]).apply(summ)
    out["fall_h5_age"] = f[f.h == 5].groupby(["ageb"]).apply(summ)
    out["fall_h20_age"] = f[f.h == 20].groupby(["ageb"]).apply(summ)
    f10 = f[f.h == 10].copy()
    f10["r5q"] = pd.qcut(f10["r5"], 5, labels=False)
    out["fall_h10_r5quint"] = f10.groupby("r5q").apply(summ)
    out["fall_h10_coin"] = f10.groupby(["coin", "r5b"]).apply(summ)
    out["fall_h10_year"] = f10.groupby(["year"]).apply(summ)
    out["fall_h10_ag"] = f10.groupby(["ag", "r5b"]).apply(summ)
    out["all_h10_trend"] = df[df.h == 10].groupby("fall").apply(summ)
    out["censored_share"] = float(f10["cens"].mean())
    return out

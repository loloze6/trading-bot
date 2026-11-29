import numpy as np
import pandas as pd

def explore(data):
    bars = data["bars"]
    out = {}
    H = [12, 18, 36]
    ev = []
    for c in bars:
        drift = {}
        sdh = {}
        for h in H:
            rr = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rr.append(cl[idx + h] / cl[idx] - 1)
            rr = np.concatenate(rr); drift[h] = rr.mean(); sdh[h] = rr.std()
        for w, b in bars[c].items():
            cl = b["close"].values; n = len(cl)
            r = np.r_[np.nan, cl[1:] / cl[:-1] - 1]
            sd = pd.Series(r).rolling(120).std().values
            run = np.zeros(n); upr = np.full(n, np.nan); cnt = 0
            for i in range(1, n):
                if r[i] > 0:
                    cnt += 1
                else:
                    run[i] = cnt
                    if cnt > 0 and not np.isnan(sd[i]):
                        upr[i] = np.log(cl[i-1] / cl[i-1-cnt]) / sd[i]
                    cnt = 0
            tr60 = pd.Series(cl).pct_change(360).values
            inprof = (b["regime"].values != "chop")
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            year = pd.to_datetime(b["timestamp"]).dt.year.values
            for h in H:
                fr = np.full(n, np.nan); fr[:n-h] = cl[h:] / cl[:n-h] - 1
                df = pd.DataFrame({"run": run, "upr": upr, "fr": fr - drift[h], "str": (fr - drift[h]) / sdh[h],
                                   "inprof": inprof, "cell": np.arange(n) // h, "day": day, "year": year,
                                   "trend": np.where(tr60 > 0.1, "rising", np.where(tr60 < -0.1, "falling", "choppy")),
                                   "isdown": (r <= 0) & (run >= 1)})
                df["coin"] = c; df["h"] = h; df["window"] = w
                ev.append(df[df["isdown"]].dropna(subset=["fr", "upr"]).groupby("cell").head(1))
    E = pd.concat(ev)

    def ct(d, col="fr"):
        s = d.groupby("day")[col].sum(); m = d[col].mean(); G = len(s)
        se = np.sqrt((s - m * d.groupby("day")[col].size()).pow(2).sum() * G / (G - 1)) / len(d)
        return pd.Series({"n": len(d), "days": G, "mean": m, "t": m / se, "strength": d["str"].mean()})

    E["runb"] = E["run"].clip(upper=6)
    out["h18_runb_all"] = E[E.h == 18].groupby("runb").apply(ct)
    out["h36_runb_all"] = E[E.h == 36].groupby("runb").apply(ct)
    out["h12_runb_all"] = E[E.h == 12].groupby("runb").apply(ct)
    out["h18_runb_trend"] = E[(E.h == 18) & (E.run >= 4)].groupby("trend").apply(ct)
    out["h18_run5plus_year"] = E[(E.h == 18) & (E.run >= 5)].groupby("year").apply(ct)
    out["h18_run5plus_coin"] = E[(E.h == 18) & (E.run >= 5)].groupby("coin").apply(ct)
    # count vs size: regression of fr on run and scaled gain, per h
    rows = {}
    for h in H:
        d = E[(E.h == h)].dropna(subset=["fr", "upr"])
        X = np.c_[np.ones(len(d)), d["run"].clip(upper=10), d["upr"].clip(-20, 20)]
        y = d["str"].values
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta
        # day-clustered se
        XtX = np.linalg.inv(X.T @ X)
        g = pd.DataFrame(X * res[:, None]).groupby(d["day"].values).sum().values
        V = XtX @ (g.T @ g) @ XtX
        se = np.sqrt(np.diag(V))
        rows[h] = {"b_count": beta[1], "t_count": beta[1] / se[1], "b_size": beta[2], "t_size": beta[2] / se[2], "n": len(d)}
    out["count_vs_size"] = pd.DataFrame(rows).T
    # size quartiles within run>=4
    d = E[(E.h == 18) & (E.run >= 3)].copy()
    d["sq"] = pd.qcut(d["upr"], 3, labels=False)
    out["h18_run3plus_sizeq"] = d.groupby("sq").apply(ct)

    # book: top trades
    T = []
    for c in data["trades"]:
        for w, t in data["trades"][c].items():
            if len(t):
                tt = t.copy(); tt["coin"] = c; tt["window"] = w; T.append(tt)
    T = pd.concat(T).sort_values("net_profit_loss_percent", ascending=False)
    T["year"] = pd.to_datetime(T["entry_time"]).dt.year
    T["days"] = T["duration_minutes"] / 1440
    top = T.head(27)
    out["top27_by_year"] = top.groupby("year")["net_profit_loss_percent"].agg(["size", "sum"])
    out["top27_by_coin"] = top.groupby("coin")["net_profit_loss_percent"].agg(["size", "sum"])
    out["trades_dur"] = pd.Series({"top27_mean_days": top["days"].mean(), "all_mean_days": T["days"].mean(),
                                   "all_median_days": T["days"].median(),
                                   "sum_excl_top27": T["net_profit_loss_percent"].iloc[27:].sum()})
    T["durq"] = pd.qcut(T["days"], 4, labels=False, duplicates="drop")
    out["trades_by_dur"] = T.groupby("durq").agg(n=("days", "size"), mdays=("days", "mean"),
                                                 mean=("net_profit_loss_percent", "mean"),
                                                 sum=("net_profit_loss_percent", "sum"))
    return out

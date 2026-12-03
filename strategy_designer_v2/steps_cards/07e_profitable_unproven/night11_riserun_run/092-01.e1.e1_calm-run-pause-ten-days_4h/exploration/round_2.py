import numpy as np, pandas as pd

def tday(u, day):
    X = pd.DataFrame({"u": u.values, "day": day.values})
    ds = (X.u - X.u.mean()).groupby(X.day).sum()
    return X.u.mean() / (np.sqrt((ds**2).sum()) / len(X)), X.day.nunique()

def explore(data):
    bars = data["bars"]; trades = data["trades"]
    out = {}
    H = [18, 60, 120]
    rows = {h: [] for h in H}
    for c in bars:
        stats = {}
        for h in H:
            grid = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl)-h, h)
                grid.extend(cl[idx+h]/cl[idx]-1)
            stats[h] = (np.mean(grid), np.std(grid))
        for w, b in bars[c].items():
            cl = b["close"].values; n = len(cl)
            up = np.r_[False, cl[1:] > cl[:-1]]
            run = np.zeros(n, int)
            for i in range(1, n):
                run[i] = run[i-1]+1 if up[i] else 0
            prior = np.r_[0, run[:-1]]
            brk = (~up) & (prior >= 1); brk[0] = False
            inprof = b["regime"].values != "chop"
            tr60 = np.full(n, np.nan); tr60[360:] = cl[360:]/cl[:-360]-1
            # 10-day and 20-day past returns
            r10 = np.full(n, np.nan); r10[60:] = cl[60:]/cl[:-60]-1
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in H:
                dr, sd = stats[h]
                fwd = np.full(n, np.nan); fwd[:n-h] = cl[h:]/cl[:n-h]-1
                df = pd.DataFrame({"fwd": fwd, "u": fwd-dr, "brk": brk, "prof": inprof, "run": prior,
                                   "tr60": tr60, "r10": r10, "cell": np.arange(n)//h, "day": day.values,
                                   "coin": c, "w": w})
                rows[h].append(df.dropna(subset=["fwd"]))
    for h in H:
        A = pd.concat(rows[h])
        # break cases in profile, first per cell
        C = A[A.brk & A.prof].groupby(["coin", "w", "cell"]).head(1)
        res = {}
        for lab, m in [("run1-3", C.run <= 3), ("run>=4", C.run >= 4), ("run>=2", C.run >= 2)]:
            t, nd = tday(C.u[m], C.day[m]); res[lab] = {"n": m.sum(), "unusual": C.u[m].mean(), "t": t, "days": nd}
        # same long-run breaks outside profile
        Co = A[A.brk & ~A.prof].groupby(["coin", "w", "cell"]).head(1)
        m = Co.run >= 4
        t, nd = tday(Co.u[m], Co.day[m]); res["run>=4 outside profile"] = {"n": m.sum(), "unusual": Co.u[m].mean(), "t": t, "days": nd}
        m = Co.run <= 3
        t, nd = tday(Co.u[m], Co.day[m]); res["run1-3 outside profile"] = {"n": m.sum(), "unusual": Co.u[m].mean(), "t": t, "days": nd}
        out[f"run groups h{h}"] = pd.DataFrame(res).T
        # profile cells graded by 60-day trend (momentum in rising calm)
        P = A[A.prof].groupby(["coin", "w", "cell"]).head(1).dropna(subset=["tr60"])
        P["q"] = pd.qcut(P.tr60, 4, labels=False, duplicates="drop")
        g = P.groupby("q").agg(n=("u", "size"), unusual=("u", "mean"), tr60=("tr60", "mean"))
        out[f"profile cells by 60d trend quartile h{h}"] = g
        # profile cells graded by 10-day past return
        P2 = P.dropna(subset=["r10"]).copy()
        P2["q"] = pd.qcut(P2.r10, 4, labels=False, duplicates="drop")
        out[f"profile cells by 10d past return quartile h{h}"] = P2.groupby("q").agg(n=("u", "size"), unusual=("u", "mean"), r10=("r10", "mean"))
        # whole-sample (all bars) by 60d trend quartile, any profile
        Al = A.groupby(["coin", "w", "cell"]).head(1).dropna(subset=["tr60"]).copy()
        Al["q"] = pd.qcut(Al.tr60, 5, labels=False, duplicates="drop")
        out[f"all cells by 60d trend quintile h{h}"] = Al.groupby("q").agg(n=("u", "size"), unusual=("u", "mean"), tr60=("tr60", "mean"))
        # correlation and t of slope: in profile, unusual vs run among breaks
        if len(C) > 10:
            rr = np.corrcoef(C.run, C.u)[0, 1]
            out[f"corr run vs unusual h{h}"] = pd.Series({"corr": rr, "n": len(C), "t_approx": rr*np.sqrt(len(C)-2)/np.sqrt(1-rr**2)})
    # trades: by entry run and by window share of gain
    T = pd.concat([t.assign(coin=c, w=w) for c in trades for w, t in trades[c].items() if len(t)])
    T["year"] = pd.to_datetime(T.entry_time).dt.year
    out["trades by year"] = T.groupby("year").agg(n=("net_profit_loss_percent", "size"), mean=("net_profit_loss_percent", "mean"),
                                                   win=("net_profit_loss_percent", lambda x: (x > 0).mean()))
    out["trades by side"] = T.groupby("side").agg(n=("net_profit_loss_percent", "size"), mean=("net_profit_loss_percent", "mean"))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r1 = c.pct_change()
            f1 = c.shift(-1) / c - 1
            mx30 = c.rolling(30).max(); mn30 = c.rolling(30).min()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "w": w, "f1": f1, "r1": r1,
                               "r5": c / c.shift(5) - 1, "r20": c / c.shift(20) - 1,
                               "pos30": (c - mn30) / (mx30 - mn30),
                               "dd30": c / mx30 - 1,
                               "clv": (c - lo) / (hi - lo), "rng": (hi - lo) / c,
                               "vol20": r1.rolling(20).std(),
                               "trend": b["regime_trend"], "ag": b["regime_agitation"],
                               "wd": ts.dt.weekday, "day": ts.dt.floor("D"),
                               "alloc": b["postRebalance_current_allocation"].astype(float)})
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby("coin")["f1"].mean()
    D["ex"] = D["f1"] - D["coin"].map(drift)
    R = D[(D.trend == "choppy") & (D.ag == "agitated") & D.ex.notna()].copy()
    out = {"regime coin-days": len(R), "days": R.day.nunique()}
    def dt(sub, col="ex"):
        m = sub[col].mean()
        dev = (sub[col] - m).groupby(sub["day"]).sum()
        se = np.sqrt((dev**2).sum()) / len(sub)
        return m, (m / se if se > 0 else np.nan), len(sub), sub.day.nunique()
    res = []
    for f in ["pos30", "dd30", "r1", "r5", "r20", "clv", "rng", "vol20"]:
        sub = R[R[f].notna()].copy()
        sub["q"] = pd.qcut(sub[f].rank(method="first"), 5, labels=[1, 2, 3, 4, 5])
        for q in [1, 2, 3, 4, 5]:
            m, t, n, nd = dt(sub[sub.q == q])
            res.append({"feat": f, "q": q, "mean_ex_bps": round(m * 1e4, 1), "t": round(t, 2), "n": n})
    out["quintiles 1d fwd"] = pd.DataFrame(res).iloc[:40]
    # book: position vs not
    R["inpos"] = R.alloc.abs() > 1e-6
    a = []
    for k, s in R.groupby("inpos"):
        m, t, n, nd = dt(s); a.append({"inpos": k, "bps": round(m * 1e4, 1), "t": round(t, 2), "n": n})
    out["in position vs not"] = pd.DataFrame(a)
    # extreme 1d moves
    sub = R.copy()
    z = sub.r1 / sub.vol20
    e = []
    for lab, mask in [("z<-2", z < -2), ("-2..-1", (z >= -2) & (z < -1)), ("-1..1", (z >= -1) & (z <= 1)),
                      ("1..2", (z > 1) & (z <= 2)), ("z>2", z > 2)]:
        s = sub[mask]
        if len(s) > 5:
            m, t, n, nd = dt(s); e.append({"bin": lab, "bps": round(m * 1e4, 1), "t": round(t, 2), "n": n})
    out["after scaled 1d move"] = pd.DataFrame(e)
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin))
    if tr:
        T = pd.concat(tr)
        out["trades"] = f"n {len(T)} mean net {T.net_profit_loss_percent.mean():.3f} win {(T.net_profit_loss_percent>0).mean():.2f} median dur days {T.duration_minutes.median()/1440:.1f}"
    return out

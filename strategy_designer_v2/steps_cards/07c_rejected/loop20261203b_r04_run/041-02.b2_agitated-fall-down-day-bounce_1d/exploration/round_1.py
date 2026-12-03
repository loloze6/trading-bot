def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # drift per horizon over all windows, non-overlapping
        drift = {}
        for h in [1, 2, 3, 5]:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            rng = (b["high"] - b["low"]).rolling(30, min_periods=20).mean()
            move = (c - c.shift(1)) / rng
            body = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            ret1d = c / c.shift(1) - 1
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for i in range(n):
                if not reg.iloc[i] or np.isnan(move.iloc[i]):
                    continue
                d = dict(coin=coin, win=w, pos=i, year=b["timestamp"].iloc[i].year if hasattr(b["timestamp"].iloc[i], "year") else pd.Timestamp(b["timestamp"].iloc[i]).year,
                         move=move.iloc[i], clv=body.iloc[i], r1=ret1d.iloc[i])
                for h in [1, 2, 3, 5]:
                    d["f%d" % h] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[h]) if i + h < n else np.nan
                    d["g%d" % h] = (i % h == 0)
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    out["n regime bars"] = len(df)
    df["mq"] = pd.qcut(df["move"], 6, labels=False)
    def summ(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    for h in [1, 2, 3, 5]:
        sub = df[df["g%d" % h]]
        t = sub.groupby("mq").apply(lambda g: summ(g, "f%d" % h))
        t["move_mean"] = sub.groupby("mq")["move"].mean()
        out["excess fwd %dd by move sextile (grid)" % h] = t
    # slope of next-day excess on move, down and up days separately
    res = {}
    for name, s in [("down", df[df.move < 0]), ("up", df[df.move > 0]), ("all", df)]:
        s = s.dropna(subset=["f1"])
        lr = stats.linregress(s["move"], s["f1"])
        res[name] = {"n": len(s), "slope%perrange": 100 * lr.slope, "t": lr.slope / lr.stderr}
    out["slope f1 on move"] = pd.DataFrame(res).T
    s = df[df.move < 0].dropna(subset=["f1"])
    out["down days by coin"] = s.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "mean%": 100 * g.f1.mean(), "corr_move_f1": g.move.corr(g.f1)}))
    out["down days by year"] = s.groupby("year").apply(lambda g: pd.Series({"n": len(g), "mean%": 100 * g.f1.mean(), "corr_move_f1": g.move.corr(g.f1)}))
    out["all regime days by year next-day excess"] = df.dropna(subset=["f1"]).groupby("year").apply(lambda g: summ(g, "f1"))
    # close location on down days
    s2 = s.copy()
    s2["cq"] = pd.qcut(s2["clv"], 4, labels=False, duplicates="drop")
    t = s2.groupby("cq").apply(lambda g: summ(g, "f1"))
    t["clv_mean"] = s2.groupby("cq")["clv"].mean()
    out["down days by close location quartile f1"] = t
    t = s2.groupby("cq").apply(lambda g: summ(g, "f3"))
    out["down days by close location quartile f3 (all bars)"] = t
    return out

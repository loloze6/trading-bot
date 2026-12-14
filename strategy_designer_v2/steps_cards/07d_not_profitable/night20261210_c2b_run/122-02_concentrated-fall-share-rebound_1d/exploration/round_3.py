def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]; days = data["days"]
    out = {}
    recs = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True).copy()
            cl = b["close"]
            b["age"] = cl.rolling(60, min_periods=20).apply(lambda x: len(x) - 1 - np.argmax(x), raw=True)
            hi60 = cl.rolling(60, min_periods=20).max()
            b["dd60"] = cl / hi60 - 1
            b["fwd5"] = cl.shift(-5) / cl - 1
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").tail(1).set_index("day")
            d = days[c][w].copy(); d["day"] = pd.to_datetime(d["day"]).dt.floor("D"); d = d.set_index("day")
            d["next_coin"] = d["coin_return"].shift(-1)
            d["inreg"] = (last["regime_trend"] == "falling") & (last["regime_agitation"] == "agitated")
            d["alloc"] = last["postRebalance_current_allocation"]; d["fc"] = last["forecast"]
            d["age"] = last["age"]; d["dd60"] = last["dd60"]; d["fwd5"] = last["fwd5"]
            d["coin"] = c; d["wn"] = int(w[1:])
            d["pos"] = np.arange(len(d))
            recs.append(d.reset_index())
    D = pd.concat(recs)
    R = D[D.inreg == True].dropna(subset=["next_coin"]).copy()
    R["held"] = R.alloc.abs() > 1e-6
    R["sig"] = R.fc > 0
    R["young"] = R.age <= 5
    R["ddb"] = pd.cut(R.dd60, [-1, -0.25, -0.12, 0.01], labels=["deep", "mid", "shallow"])
    R["pr"] = np.where(R.held, R.alloc * R.next_coin, 0.0)
    def s(g):
        x = g.next_coin
        return pd.Series({"n": len(g), "coin_bps": x.mean()*1e4, "t": x.mean()/(x.std()/np.sqrt(len(g))) if len(g) > 2 else np.nan,
                          "pos_bps": g.pr.mean()*1e4})
    out["by_young_sig"] = R.groupby(["young", "sig"]).apply(s)
    out["by_dd_sig"] = R.groupby(["ddb", "sig"]).apply(s)
    # grid 5-day forward (non-overlapping, positions 0,5,..)
    Gd = R[(R.pos % 5 == 0)].dropna(subset=["fwd5"])
    def g5(g):
        return pd.Series({"n": len(g), "fwd5_%": g.fwd5.mean()*100, "t": g.fwd5.mean()/(g.fwd5.std()/np.sqrt(len(g))) if len(g) > 2 else np.nan})
    out["grid_young_sig"] = Gd.groupby(["young", "sig"]).apply(g5)
    out["grid_dd_sig"] = Gd.groupby(["ddb", "sig"]).apply(g5)
    def book(mask):
        X = R.copy(); X["r"] = np.where(mask(X), X.pr, 0.0)
        bk = X.groupby(["wn", "day"]).r.mean().sort_index()
        v = (1 + bk).cumprod(); dd = (v / v.cummax() - 1).min()
        yr = v.iloc[-1] ** (365 / len(bk)) - 1
        wv = bk.groupby(level=0).apply(lambda z: z.mean()*1e4)
        return pd.Series({"sharpe": bk.mean()/bk.std()*np.sqrt(365), "yearly": yr, "maxdd": dd, "calmar": yr/abs(dd),
                          "worst_window_bps": wv.min(), "share_held": (mask(X) & X.held).mean()})
    out["book_all"] = book(lambda X: X.held)
    out["book_drop_age_le5"] = book(lambda X: X.held & (X.age > 5))
    out["book_drop_shallow"] = book(lambda X: X.held & (X.dd60 <= -0.12))
    out["book_drop_both"] = book(lambda X: X.held & (X.age > 5) & (X.dd60 <= -0.12))
    return out

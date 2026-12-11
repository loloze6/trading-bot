def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]; days = data["days"]
    out = {}
    recs = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True).copy()
            cl = b["close"]
            age = cl.rolling(60, min_periods=20).apply(lambda x: len(x) - 1 - np.argmax(x), raw=True)
            hi60 = cl.rolling(60, min_periods=20).max()
            b["age"] = age; b["dd60"] = cl / hi60 - 1
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").tail(1).set_index("day")
            d = days[c][w].copy(); d["day"] = pd.to_datetime(d["day"]).dt.floor("D"); d = d.set_index("day")
            d["next_book"] = d["book_return"].shift(-1); d["next_coin"] = d["coin_return"].shift(-1)
            d["inreg"] = (last["regime_trend"] == "falling") & (last["regime_agitation"] == "agitated")
            d["alloc"] = last["postRebalance_current_allocation"]; d["fc"] = last["forecast"]
            d["age"] = last["age"]; d["dd60"] = last["dd60"]
            d["coin"] = c; d["wn"] = int(w[1:])
            recs.append(d.reset_index())
    D = pd.concat(recs)
    R = D[D.inreg == True].dropna(subset=["next_book"]).copy()
    R["held"] = R.alloc.abs() > 1e-6
    H = R[R.held].copy()
    H["pos_ret"] = H.alloc * H.next_coin
    H["age_q"] = pd.qcut(H.age, 3, labels=False, duplicates="drop")
    H["dd_q"] = pd.qcut(H.dd60, 3, labels=False, duplicates="drop")
    def s(g):
        return pd.Series({"n": len(g), "pos_bps": g.pos_ret.mean()*1e4, "t": g.pos_ret.mean()/(g.pos_ret.std()/np.sqrt(len(g))),
                          "coin_bps": g.next_coin.mean()*1e4, "worst_pos": g.pos_ret.min(), "age_mean": g.age.mean()})
    out["held_by_age"] = H.groupby("age_q").apply(s)
    out["held_by_dd"] = H.groupby("dd_q").apply(s)
    out["age_cuts"] = H.groupby("age_q").age.agg(["min", "max"])
    # condition alone: regime days not held, by age
    N = R[~R.held].copy()
    N["age_q"] = pd.cut(N.age, [-1] + list(H.groupby("age_q").age.max().values[:-1]) + [999], labels=False)
    out["notheld_coin_by_age"] = N.groupby("age_q").next_coin.agg(["size", lambda x: x.mean()*1e4])
    # hypothetical books: keep all / drop old-leg positions
    med = H.age.quantile(2/3)
    def book(mask):
        X = R.copy(); X["r"] = np.where(mask(X), X.alloc * X.next_coin, 0.0)
        bk = X.groupby(["wn", "day"]).r.mean().sort_index()
        v = (1 + bk).cumprod(); dd = (v / v.cummax() - 1).min()
        yr = v.iloc[-1] ** (365 / len(bk)) - 1
        return pd.Series({"days": len(bk), "sharpe": bk.mean()/bk.std()*np.sqrt(365), "yearly": yr, "maxdd": dd, "calmar": yr/abs(dd)})
    out["book_all"] = book(lambda X: X.held)
    out["book_young_only"] = book(lambda X: X.held & (X.age <= med))
    out["book_age_scaled"] = book(lambda X: X.held & (X.age <= H.age.quantile(0.5)))
    out["age_cut_used"] = med
    # worst 15 held position-days: their age
    out["worst_days_age"] = H.nsmallest(15, "pos_ret")[["wn", "age", "dd60", "fc", "pos_ret"]].assign(day=None).drop(columns="day").describe().loc[["mean", "50%"]]
    return out

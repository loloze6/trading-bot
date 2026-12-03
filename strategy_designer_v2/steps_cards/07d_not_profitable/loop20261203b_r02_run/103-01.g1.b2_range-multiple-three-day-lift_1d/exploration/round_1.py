def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["coin"] = coin; b["w"] = w; b["wn"] = int(w[1:])
            b["pos"] = range(len(b))
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"].fillna(0)
            v = b["postRebalance_total_value"]
            b["bookret_next"] = v.shift(-1) / v - 1
            b["coinret_next"] = b["close"].shift(-1) / b["close"] - 1
            b["fwd3"] = b["close"].shift(-3) / b["close"] - 1
            rng = (b["high"] - b["low"])
            b["rm"] = rng / rng.rolling(20).mean()
            b["dayret"] = b["close"] / b["close"].shift(1) - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret5"] = b["close"] / b["close"].shift(5) - 1
            b["clpos"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            # age in regime
            age = []; a = 0
            for r in b["inreg"]:
                a = a + 1 if r else 0
                age.append(a)
            b["age"] = age
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # drift per coin for 3-bar grid
    B["grid"] = B["pos"] % 3 == 0
    drift = B[B["grid"]].groupby("coin")["fwd3"].mean()
    B["ex3"] = B["fwd3"] - B["coin"].map(drift)
    R = B[B["inreg"] & B["bookret_next"].notna()].copy()
    # daily book on regime days
    R["key"] = R["timestamp"]
    daily = R.groupby(["wn", "timestamp"]).agg(book=("bookret_next", "mean"), hold=("coinret_next", "mean"), n=("coin", "count"), alloc=("alloc", "mean")).reset_index().sort_values(["wn", "timestamp"])
    val = (1 + daily["book"]).cumprod()
    dd = val / val.cummax() - 1
    daily["dd"] = dd.values
    out["book summary"] = pd.Series({"days": len(daily), "mean bps": daily.book.mean()*1e4, "sd%": daily.book.std()*100,
                                     "maxdd%": dd.min()*100, "sharpe": daily.book.mean()/daily.book.std()*np.sqrt(365)})
    # deepest fall episode
    trough = dd.idxmin(); peak = val.loc[:trough].idxmax()
    ep = daily.loc[peak:trough]
    out["deepest fall"] = pd.Series({"days": len(ep), "book sum%": ep.book.sum()*100, "hold sum%": ep.hold.sum()*100,
                                     "mean alloc": ep.alloc.mean(), "windows": str(sorted(ep.wn.unique()))})
    # dd per window
    daily["val"] = val.values
    out["per window"] = daily.groupby("wn").agg(days=("book", "size"), book_sum=("book", lambda x: x.sum()*100), hold_sum=("hold", lambda x: x.sum()*100), mindd=("dd", "min"), alloc=("alloc", "mean"))
    # worst days: what held
    worst = R.loc[R["bookret_next"] < R["bookret_next"].quantile(0.05)]
    out["worst 5% coin-days profile"] = pd.DataFrame({"worst": worst[["alloc", "rm", "dayret", "ret20", "ret5", "clpos", "age"]].mean(), "all held": R[R.alloc > 0][["alloc", "rm", "dayret", "ret20", "ret5", "clpos", "age"]].mean()})
    # grid cases in regime: excess by conditions
    G = B[B["grid"] & B["inreg"] & B["ex3"].notna() & B["rm"].notna()].copy()
    G["rmq"] = pd.qcut(G["rm"], 5, labels=False)
    out["ex3 by rm quintile"] = G.groupby("rmq").agg(n=("ex3", "size"), rm=("rm", "mean"), ex3=("ex3", lambda x: x.mean()*100), sd=("ex3", lambda x: x.std()*100), worst=("ex3", lambda x: x.quantile(0.05)*100))
    G["wide"] = G["rm"] > 1
    G["up"] = G["dayret"] > 0
    out["ex3 wide x day sign"] = G.groupby(["wide", "up"]).agg(n=("ex3", "size"), ex3=("ex3", lambda x: x.mean()*100), p5=("ex3", lambda x: x.quantile(0.05)*100))
    G["r20q"] = pd.qcut(G["ret20"], 3, labels=False)
    out["ex3 wide x ret20 tercile"] = G.groupby(["wide", "r20q"]).agg(n=("ex3", "size"), ret20=("ret20", "mean"), ex3=("ex3", lambda x: x.mean()*100), p5=("ex3", lambda x: x.quantile(0.05)*100))
    G["cq"] = pd.cut(G["clpos"], [-0.01, 0.33, 0.67, 1.01], labels=False)
    out["ex3 wide x close position"] = G.groupby(["wide", "cq"]).agg(n=("ex3", "size"), ex3=("ex3", lambda x: x.mean()*100), p5=("ex3", lambda x: x.quantile(0.05)*100))
    G["ageq"] = pd.cut(G["age"], [0, 20, 60, 1e9], labels=False)
    out["ex3 wide x regime age"] = G.groupby(["wide", "ageq"]).agg(n=("ex3", "size"), ex3=("ex3", lambda x: x.mean()*100), p5=("ex3", lambda x: x.quantile(0.05)*100))
    out["ex3 wide by coin"] = G.groupby(["coin", "wide"]).agg(n=("ex3", "size"), ex3=("ex3", lambda x: x.mean()*100))
    # trades
    T = pd.concat([t.assign(coin=c, w=w) for c, ws in data["trades"].items() for w, t in ws.items() if len(t)], ignore_index=True)
    T["dur"] = T["duration_minutes"] / 1440
    T["durq"] = pd.cut(T["dur"], [0, 3.5, 6.5, 12, 1e9])
    out["trades by duration"] = T.groupby("durq").agg(n=("net_profit_loss_percent", "size"), net=("net_profit_loss_percent", "mean"), gross=("profit_loss_percent", "mean"), worst=("net_profit_loss_percent", "min"))
    return out

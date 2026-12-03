def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(90, min_periods=30).std()
            b["nxt"] = c.shift(-1) / c - 1
            b["z"] = r / sd
            b["z2"] = (c / c.shift(2) - 1) / (sd * np.sqrt(2))
            b["z3"] = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            b["prev_r"] = r.shift(1)
            b["r10"] = c / c.shift(10) - 1
            b["alloc"] = b["postRebalance_current_allocation"]
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","win","year","nxt","z","z2","z3","prev_r","r10","forecast","alloc","inreg"]])
    d = pd.concat(rows, ignore_index=True)
    d["ex"] = d["nxt"] - d["coin"].map(d.groupby("coin")["nxt"].mean())
    reg = d[d["inreg"] & d["nxt"].notna()].copy()
    sig = reg[reg["forecast"] > 0].copy(); ns = reg[reg["forecast"] <= 0].copy()
    def summ(g):
        n = len(g)
        return pd.Series({"n": n, "mean_nxt": g["nxt"].mean(), "mean_ex": g["ex"].mean(),
                          "t_ex": g["ex"].mean() / (g["ex"].std() / np.sqrt(n)) if n > 2 else np.nan})
    out = {}
    # condition alone: previous day fall, no signal today
    out["prevdown_nosig_vs_sig"] = pd.DataFrame({
        "prev_down_nosig": summ(ns[ns["prev_r"] < 0]), "prev_up_nosig": summ(ns[ns["prev_r"] >= 0]),
        "prev_down_sig": summ(sig[sig["prev_r"] < 0]), "prev_up_sig": summ(sig[sig["prev_r"] >= 0])})
    # multi-day scaled fall, over all regime bars: graded?
    for k in ["z", "z2", "z3"]:
        x = reg[reg[k] < 0].copy()
        x["q"] = pd.qcut(x[k].rank(method="first"), 5, labels=False)
        out["regdown_by_" + k] = x.groupby("q").apply(summ).join(x.groupby("q")[k].mean().rename(k))
    # z2 on bars where today's z>=0 (condition without today's signal)
    x = reg[(reg["z"] >= 0) & (reg["z2"] < 0)].copy()
    x["q"] = pd.qcut(x["z2"].rank(method="first"), 3, labels=False)
    out["z2_when_today_up"] = x.groupby("q").apply(summ)
    # top quintile of sig by year
    sig["top"] = sig["forecast"] >= sig["forecast"].quantile(0.6)
    out["top40_by_year"] = sig[sig["top"]].groupby("year").apply(summ)
    out["bottom60_by_year"] = sig[~sig["top"]].groupby("year").apply(summ)
    # alloc vs forecast
    out["alloc_per_forecast"] = sig.groupby(pd.qcut(sig["forecast"], 5))["alloc"].agg(["mean", "max"]).reset_index(drop=True)
    return out

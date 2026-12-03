def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["bookret"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["r1"] = b["close"] / b["close"].shift(1) - 1
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["fwd3"] = b["close"].shift(-3) / b["close"] - 1
            # max forecast over the last 3 bars (signal still alive in a 3-day hold)
            b["fmax3"] = b["forecast"].rolling(3, min_periods=1).max()
            b["coin"] = coin; b["wnum"] = int(w[1:])
            b["g"] = (np.arange(len(b)) % 3 == 0)
            rows.append(b)
    B = pd.concat(rows)
    R = B[B["inreg"]].dropna(subset=["bookret"]).copy()
    out["forecast_dist"] = R["forecast"].describe()
    R["fb"] = pd.cut(R["fmax3"], [-0.1, 8, 11, 14, 21])
    out["daily_by_fmax3"] = R.groupby("fb").agg(n=("bookret", "size"), book_bps=("bookret", lambda x: x.mean()*1e4), coin_bps=("ret1", lambda x: x.mean()*1e4), pos=("pos", "mean"), book_sum=("bookret", "sum"))
    R["r20pos"] = R["r20"] > R.groupby("coin")["r20"].transform("median")
    out["daily_by_fmax3_r20"] = R.groupby(["fb", "r20pos"]).agg(n=("bookret", "size"), coin_bps=("ret1", lambda x: x.mean()*1e4), book_sum=("bookret", "sum"))
    def book(mask, name):
        d = R.copy()
        d["br"] = np.where(mask(d), d["bookret"], 0.0)
        day = d.groupby(["wnum", "timestamp"])["br"].mean().reset_index().sort_values(["wnum", "timestamp"])
        eq = (1 + day["br"]).cumprod(); dd = (eq / eq.cummax() - 1).min()
        yr = eq.iloc[-1] ** (365 / len(day)) - 1
        sh = day["br"].mean() / day["br"].std() * np.sqrt(365)
        return pd.Series({"yearly": yr, "maxdd": dd, "calmar": yr / -dd, "sharpe": sh, "share_in": mask(d).mean()})
    out["sim_books"] = pd.DataFrame({
        "all": book(lambda d: d["forecast"] > -1, "all"),
        "fmax3>11": book(lambda d: d["fmax3"] > 11, ""),
        "fmax3>14": book(lambda d: d["fmax3"] > 14, ""),
        "r20 above med": book(lambda d: d["r20pos"], ""),
        "fmax3>11 & r20": book(lambda d: (d["fmax3"] > 11) & d["r20pos"], ""),
    }).T
    # drawdown episode detail
    day = R.groupby(["wnum", "timestamp"]).agg(br=("bookret", "mean"), cr=("ret1", "mean"), fc=("forecast", "mean"), fm=("fmax3", "mean"), r20=("r20", "mean"), pos=("pos", "mean")).reset_index().sort_values(["wnum", "timestamp"]).reset_index(drop=True)
    eq = (1 + day["br"]).cumprod(); dd = eq / eq.cummax() - 1
    tr = dd.idxmin(); pk = eq.loc[:tr].idxmax()
    ep = day.loc[pk:tr]
    out["episode"] = pd.Series({"fc_mean": ep["fc"].mean(), "fmax3_mean": ep["fm"].mean(), "r20_mean": ep["r20"].mean(), "r20_regime_mean": R["r20"].mean(), "fc_regime_mean": R["forecast"].mean(), "share_days_fmax3>11": (ep["fm"] > 11).mean(), "book_on_fm>11": ep.loc[ep["fm"] > 11, "br"].sum(), "book_on_fm<=11": ep.loc[ep["fm"] <= 11, "br"].sum()})
    # condition check on grid, fwd3
    G = R[R["g"]].dropna(subset=["fwd3"]).copy()
    G["wide"] = G["forecast"] > G["forecast"].median()
    def s(g):
        return pd.Series({"n": len(g), "fwd3_pct": g["fwd3"].mean()*100, "t": g["fwd3"].mean()/g["fwd3"].std()*np.sqrt(len(g))})
    out["grid_wide_x_r20"] = G.groupby(["wide", "r20pos"]).apply(s)
    G["wq"] = pd.qcut(G["forecast"].rank(method="first"), 3, labels=False)
    out["grid_terc_r20pos"] = G[G["r20pos"]].groupby("wq").apply(s)
    out["grid_terc_by_window"] = G.groupby(["wnum", "wq"]).apply(s)
    return out

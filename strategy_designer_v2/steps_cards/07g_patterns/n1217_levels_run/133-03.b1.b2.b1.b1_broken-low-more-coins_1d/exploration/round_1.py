def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            fwd = np.full(n, np.nan)
            fwd[:n-H] = c[H:] / c[:n-H] - 1
            r1 = pd.Series(c).pct_change().values
            r5p = pd.Series(c).pct_change(5).values
            vol20 = pd.Series(r1).rolling(20).std().values
            lo20 = b["low"].rolling(20).min().values
            hi20 = b["high"].rolling(20).max().values
            pos20 = (c - lo20) / (hi20 - lo20)
            df = pd.DataFrame({
                "coin": coin, "w": w, "i": np.arange(n), "fwd": fwd, "r1": r1, "r5p": r5p,
                "vol20": vol20, "pos20": pos20,
                "inreg": (b["regime"] == "trending").values,
                "fc": b["forecast"].values,
                "alloc": b["postRebalance_current_allocation"].values,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
                "year": pd.to_datetime(b["timestamp"]).dt.year.values,
            })
            df["grid"] = (df["i"] % H == 0)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    drift = A.loc[A.grid, "fwd"].mean()
    usual = A.loc[A.grid, "fwd"].std()
    G = A[A.grid & A.fwd.notna()].copy()
    G["ex"] = G["fwd"] - drift
    out = {"drift_usual": pd.Series({"drift10": drift, "usual10": usual, "n_grid": len(G)})}

    def summ(g):
        x = g["ex"]
        return pd.Series({"n": len(x), "mean_ex": x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})

    out["in_vs_out_regime"] = G.groupby("inreg").apply(summ)
    Gi = G[G.inreg]
    out["inreg_by_trend_agit"] = Gi.groupby(["trend", "agit"]).apply(summ)
    out["outreg_by_trend_agit"] = G[~G.inreg].groupby(["trend", "agit"]).apply(summ)
    Gi2 = Gi.copy()
    Gi2["fcq"] = pd.qcut(Gi2["fc"].rank(method="first"), 4, labels=False)
    out["inreg_by_fc_quartile"] = Gi2.groupby("fcq").apply(summ).join(Gi2.groupby("fcq")["fc"].mean())
    Gi2["posq"] = pd.qcut(Gi2["pos20"].rank(method="first"), 4, labels=False)
    out["inreg_by_pos20_q"] = Gi2.groupby("posq").apply(summ)
    G2 = G.copy()
    G2["r5q"] = pd.qcut(G2["r5p"].rank(method="first"), 5, labels=False)
    out["all_by_prior5d_quint"] = G2.groupby("r5q").apply(summ).join(G2.groupby("r5q")["r5p"].mean())
    G2["volq"] = pd.qcut(G2["vol20"].rank(method="first"), 5, labels=False)
    out["all_by_vol_quint"] = G2.groupby("volq").apply(summ)
    out["all_by_pos20_quint"] = G2.assign(pq=pd.qcut(G2["pos20"].rank(method="first"), 5, labels=False)).groupby("pq").apply(summ)
    out["all_by_trend_agit"] = G.groupby(["trend", "agit"]).apply(summ)
    out["inreg_by_year"] = Gi.groupby("year").apply(summ)

    # book daily
    D = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            bb = data["bars"][coin][w]
            dd = d.copy()
            dd["coin"] = coin; dd["w"] = w
            dd["alloc"] = bb["postRebalance_current_allocation"].values[:len(dd)] if len(bb) == len(dd) else np.nan
            dd["trend"] = bb["regime_trend"].values[:len(dd)] if len(bb) == len(dd) else np.nan
            dd["agit"] = bb["regime_agitation"].values[:len(dd)] if len(bb) == len(dd) else np.nan
            dd["trend_prev"] = dd["trend"].shift(1); dd["agit_prev"] = dd["agit"].shift(1)
            dd["alloc_prev"] = dd["alloc"].shift(1)
            D.append(dd)
    D = pd.concat(D, ignore_index=True)
    Dp = D[D.alloc_prev.abs() > 1e-6]
    out["book_inpos_by_regime_prev"] = Dp.groupby(["trend_prev", "agit_prev"]).agg(n=("book_return", "size"), mean_bk=("book_return", "mean"), mean_coin=("coin_return", "mean"), mean_alloc=("alloc_prev", "mean"))
    out["book_by_window"] = D.groupby("w").agg(mean_bk=("book_return", "mean"), coin=("coin_return", "mean"), share_pos=("alloc_prev", lambda s: (s.abs() > 1e-6).mean()))
    T = []
    for coin, ws in data["trades"].items():
        for w, t in ws.items():
            if len(t): T.append(t.assign(coin=coin))
    T = pd.concat(T, ignore_index=True)
    T["dur_d"] = T["duration_minutes"] / 1440
    out["trades"] = pd.Series({"n": len(T), "mean_net": T.net_profit_loss_percent.mean(), "mean_gross": T.profit_loss_percent.mean(),
                               "win": (T.profit_loss_percent > 0).mean(), "mean_dur_d": T.dur_d.mean(), "median_dur_d": T.dur_d.median()})
    out["trades_by_dur_q"] = T.assign(q=pd.qcut(T.dur_d.rank(method="first"), 4, labels=False)).groupby("q").agg(dur=("dur_d", "mean"), gross=("profit_loss_percent", "mean"), n=("dur_d", "size"))
    return out

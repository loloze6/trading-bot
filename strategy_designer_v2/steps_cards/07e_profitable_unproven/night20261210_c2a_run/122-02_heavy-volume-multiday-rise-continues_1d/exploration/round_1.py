def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # ---- book decomposition on daily returns, days of regime (rising)
    rows = []
    for c in days:
        for w, d in days[c].items():
            b = bars[c][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"])
            dd = dd.set_index("day")
            dd["pos"] = last["postRebalance_current_allocation"].reindex(dd.index)
            dd["trend"] = last["regime_trend"].reindex(dd.index)
            dd["agit"] = last["regime_agitation"].reindex(dd.index)
            dd["pos_prev"] = dd["pos"].shift(1)
            dd["trend_prev"] = dd["trend"].shift(1)
            dd["agit_prev"] = dd["agit"].shift(1)
            dd["coin"] = c; dd["win"] = w
            rows.append(dd.reset_index())
    D = pd.concat(rows)
    D["year"] = pd.to_datetime(D["day"]).dt.year
    mu = D.groupby("coin")["coin_return"].mean()
    D["mu"] = D["coin"].map(mu)
    R = D[D["trend_prev"] == "rising"].dropna(subset=["book_return", "coin_return", "pos_prev"])
    R = R.assign(drift=R["pos_prev"] * R["mu"], timing=R["pos_prev"] * (R["coin_return"] - R["mu"]))
    daily = R.groupby("day")[["book_return", "coin_return", "drift", "timing"]].mean()
    out["book_decomp_bps"] = (daily.mean() * 1e4).round(2)
    out["n_days"] = len(daily)
    out["by_coin"] = R.groupby("coin").agg(book_bps=("book_return", lambda x: x.mean() * 1e4), n=("book_return", "size"),
                                           sum_book=("book_return", "sum"), drift_bps=("drift", lambda x: x.mean() * 1e4)).round(3)
    out["by_window"] = R.groupby("win").agg(book_bps=("book_return", lambda x: x.mean() * 1e4), n=("book_return", "size"),
                                            sum_book=("book_return", "sum"), hold_bps=("coin_return", lambda x: x.mean() * 1e4)).round(2)
    out["by_agit"] = R.groupby("agit_prev").agg(book_bps=("book_return", lambda x: x.mean() * 1e4), n=("book_return", "size"),
                                                inpos=("pos_prev", lambda x: (x > 0).mean()), hold_bps=("coin_return", lambda x: x.mean() * 1e4)).round(2)
    # ---- grid analysis in rising regime: 5d rise, volume ratio, horizons
    cases = []
    for c in bars:
        mus = {}
        for h in (1, 5, 10, 20):
            rr = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rr += list(cl[idx + h] / cl[idx] - 1)
            mus[h] = np.mean(rr) if rr else np.nan
        for w, b in bars[c].items():
            cl = b["close"].values; v = b["volume"].values; n = len(cl)
            for t in range(35, n, 5):
                r5 = cl[t] / cl[t - 5] - 1
                vr = np.log(v[t - 4:t + 1].mean() / max(v[t - 34:t - 4].mean(), 1e-12))
                rec = dict(coin=c, win=w, trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t], r5=r5, vr=vr,
                           r20=cl[t] / cl[t - 20] - 1 if t >= 20 else np.nan, fc=b["forecast"].iloc[t])
                for h in (1, 5, 10, 20):
                    rec[f"x{h}"] = cl[t + h] / cl[t] - 1 - mus[h] if t + h < n else np.nan
                cases.append(rec)
    C = pd.DataFrame(cases)
    Cr = C[C["trend"] == "rising"]
    def tab(df, col, q=4):
        g = pd.qcut(df[col], q, labels=False, duplicates="drop")
        res = df.groupby(g)[["x1", "x5", "x10", "x20"]].mean() * 100
        res["n"] = df.groupby(g).size()
        res["mid"] = df.groupby(g)[col].median()
        return res.round(3)
    out["rising_by_r5_q"] = tab(Cr, "r5")
    out["rising_up5_by_vr_q"] = tab(Cr[Cr["r5"] > 0], "vr")
    out["rising_down5_by_vr_q"] = tab(Cr[Cr["r5"] <= 0], "vr")
    out["rising_by_r20_q"] = tab(Cr.dropna(subset=["r20"]), "r20")
    out["all_by_trend"] = C.groupby(["trend"])[["x5", "x10", "x20"]].agg(["mean", "count"]).round(4)
    out["rising_up5_by_agit"] = Cr[Cr["r5"] > 0].groupby("agit")[["x5", "x10"]].agg(["mean", "count"]).round(4)
    def tt(s):
        s = s.dropna(); return pd.Series({"mean%": s.mean() * 100, "t": s.mean() / (s.std() / np.sqrt(len(s))), "n": len(s)})
    out["rising_up5_vs_down5_x5"] = pd.DataFrame({"up5": tt(Cr[Cr.r5 > 0].x5), "down5": tt(Cr[Cr.r5 <= 0].x5),
                                                   "up5_vr_pos": tt(Cr[(Cr.r5 > 0) & (Cr.vr > 0)].x5),
                                                   "up5_vr_neg": tt(Cr[(Cr.r5 > 0) & (Cr.vr <= 0)].x5)}).round(3)
    return out

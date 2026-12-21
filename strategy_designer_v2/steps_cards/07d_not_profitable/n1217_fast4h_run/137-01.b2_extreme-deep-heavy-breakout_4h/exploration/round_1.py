def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [3, 6, 12, 18]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        # drift and usual move per horizon over non-overlapping grids
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr.extend(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            f = b["forecast"].fillna(0).values
            c = b["close"].values
            raw = b.get("debug_info.components.deep_heavy_break.last_history_value")
            raw = raw.values if raw is not None else np.full(len(b), np.nan)
            prev = np.r_[0, f[:-1]]
            sig = (f >= 2) & (f - prev >= 2)
            n = len(b)
            for g in range(0, n, 3):
                cell = [i for i in range(g, min(g + 3, n)) if sig[i]]
                if not cell:
                    continue
                i = cell[0]
                r = {"coin": coin, "w": w, "f": f[i], "raw": raw[i],
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                     "hour": pd.Timestamp(b["timestamp"].iloc[i]).hour,
                     "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                     "ret6d": c[i] / c[i - 36] - 1 if i >= 36 else np.nan,
                     "ret1d": c[i] / c[i - 6] - 1 if i >= 6 else np.nan}
                for h in H:
                    if i + h < n:
                        r[f"x{h}"] = c[i + h] / c[i] - 1 - drift[(coin, h)]
                        r[f"t{h}"] = c[i + h] / c[i] - 1
                rows.append(r)
    df = pd.DataFrame(rows)
    out["n_cases"] = len(df)
    def summ(g):
        d = {"n": len(g)}
        for h in H:
            d[f"tot{h}"] = g[f"t{h}"].mean() * 100
            d[f"x{h}"] = g[f"x{h}"].mean() * 100
        d["t_x3"] = stats.ttest_1samp(g["x3"].dropna(), 0).statistic if len(g) > 5 else np.nan
        return pd.Series(d)
    out["all"] = summ(df)
    df["fbin"] = pd.cut(df["f"], [1.9, 5, 10, 19.99, 20.1])
    out["by_forecast"] = df.groupby("fbin").apply(summ)
    out["by_trend_agit"] = df.groupby(["trend", "agit"]).apply(summ)
    df["r6bin"] = pd.qcut(df["ret6d"], 4)
    out["by_prior6d"] = df.groupby("r6bin").apply(summ)
    df["r1bin"] = pd.qcut(df["ret1d"], 4)
    out["by_prior1d"] = df.groupby("r1bin").apply(summ)
    out["by_window"] = df.groupby("w").apply(summ)[["n", "tot3", "x3", "tot12", "x12"]]
    # book daily
    dl = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"])
            dd = dd.merge(last[["regime_trend", "regime_agitation", "postRebalance_current_allocation"]].reset_index(), on="day", how="left")
            dd["trend_prev"] = dd["regime_trend"].shift(1)
            dd["agit_prev"] = dd["regime_agitation"].shift(1)
            dd["coin"] = coin; dd["w"] = w
            dl.append(dd)
    D = pd.concat(dl)
    D = D.dropna(subset=["book_return"])
    D["inpos"] = D["book_return"].abs() > 1e-12
    g = D.groupby(["trend_prev", "agit_prev"]).agg(n=("book_return", "size"), book_bps=("book_return", lambda x: x.mean() * 1e4),
        hold_bps=("coin_return", lambda x: x.mean() * 1e4), share_inpos=("inpos", "mean"))
    out["book_by_regime_coinday"] = g
    port = D.groupby(["w", "day"]).agg(br=("book_return", "mean"), cr=("coin_return", "mean")).reset_index().sort_values(["w", "day"])
    port["wn"] = port["w"].str[1:].astype(int)
    port = port.sort_values(["wn", "day"])
    v = (1 + port["br"]).cumprod(); dd_ = v / v.cummax() - 1
    port["dd"] = dd_.values
    out["book_sharpe"] = port["br"].mean() / port["br"].std() * np.sqrt(365)
    out["hold_sharpe"] = port["cr"].mean() / port["cr"].std() * np.sqrt(365)
    out["maxdd"] = dd_.min()
    out["by_window_book"] = port.groupby("wn").agg(book_bps=("br", lambda x: x.mean()*1e4), hold_bps=("cr", lambda x: x.mean()*1e4), mindd=("dd", "min"))
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values() if len(t)])
    out["trades"] = pd.Series({"n": len(T), "gross_mean": T["profit_loss_percent"].mean(), "net_mean": T["net_profit_loss_percent"].mean(),
        "win_gross": (T["profit_loss_percent"] > 0).mean(), "dur_h_median": T["duration_minutes"].median() / 60, "dur_h_mean": T["duration_minutes"].mean()/60})
    return out

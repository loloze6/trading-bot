def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").agg(trend=("regime_trend", "last"), agit=("regime_agitation", "last"),
                                        alloc=("postRebalance_current_allocation", "last"))
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.merge(last, left_on="day", right_index=True, how="left")
            dd["trend_prev"] = dd["trend"].shift(1); dd["agit_prev"] = dd["agit"].shift(1)
            dd["coin"] = coin; dd["w"] = w
            rows.append(dd)
    D = pd.concat(rows)
    R = D[D["trend_prev"] == "rising"].dropna(subset=["book_return"]).copy()
    def sh(df):
        daily = df.groupby("day")["book_return"].mean()
        hold = df.groupby("day")["coin_return"].mean()
        return pd.Series({"days": len(daily), "sharpe": daily.mean() / daily.std() * np.sqrt(365),
                          "hold_sharpe": hold.mean() / hold.std() * np.sqrt(365)})
    out["sharpe_variants"] = pd.DataFrame({
        "all": sh(R), "no_DOGE": sh(R[R.coin != "DOGEUSD"]), "no_w16": sh(R[R.w != "w16"]),
        "no_DOGE_no_w16": sh(R[(R.coin != "DOGEUSD") & (R.w != "w16")]),
        "no_unknown_agit": sh(R[R.agit_prev != "unknown"]), "only_unknown_agit": sh(R[R.agit_prev == "unknown"])}).T
    top = R.sort_values("book_return", ascending=False).head(20)
    out["top20_by_coin_window"] = top.groupby(["coin", "w"]).size()
    out["top20_agit"] = top["agit_prev"].value_counts()
    # trades
    T = []
    for coin, ws in data["trades"].items():
        for w, t in ws.items():
            t = t.copy(); t["coin"] = coin; t["w"] = w; T.append(t)
    T = pd.concat(T)
    p = T["net_profit_loss_percent"]
    out["trades_summary"] = pd.Series({"n": len(T), "mean_net_%": p.mean(), "median_net_%": p.median(),
        "win_share": (p > 0).mean(), "share_of_sum_top10": p.sort_values(ascending=False).head(10).sum() / p.sum(),
        "share_of_sum_top50": p.sort_values(ascending=False).head(50).sum() / p.sum(),
        "mean_hours": T["duration_minutes"].mean() / 60})
    # event study: rising, heavy up bars; split by swing expanding (short vol vs long vol) and by up-bar size
    ev = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True); c = b["close"]; v = b["volume"]
            r1 = c / c.shift(1) - 1
            lr = np.log(c).diff()
            vs = lr.rolling(30).std(); vl = lr.rolling(540).std()
            f = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                              "vr": v / v.shift(1).rolling(30).mean(), "r1": r1,
                              "z": r1 / lr.rolling(180).std(), "volexp": vs / vl,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "ts": pd.to_datetime(b["timestamp"]), "f6": c.shift(-6) / c - 1})
            ev.append(f)
    E = pd.concat(ev, ignore_index=True)
    E["day"] = E["ts"].dt.floor("D")
    g = E[E.pos % 6 == 0].dropna(subset=["f6"])
    E["u6"] = E["f6"] - E["coin"].map(g.groupby("coin")["f6"].mean())
    def stat(sub):
        sub = sub.dropna(subset=["u6"]).copy(); sub["cell"] = sub["pos"] // 6
        sub = sub.groupby(["coin", "w", "cell"]).head(1); n = len(sub)
        if n < 20: return pd.Series({"n": n})
        u = sub["u6"]; dsd = (u - u.mean()).groupby(sub["day"]).sum()
        return pd.Series({"n": n, "days": sub["day"].nunique(), "unusual_%": u.mean() * 100,
                          "t": u.mean() / (np.sqrt((dsd ** 2).sum()) / n)})
    H = E[(E.trend == "rising") & (E.r1 > 0) & (E.vr >= 1.5)].copy()
    H["volexp_q"] = pd.qcut(H["volexp"], 3, labels=["contracting", "mid", "expanding"])
    H["z_q"] = pd.qcut(H["z"], 3, labels=["small", "mid", "large"])
    out["rising_heavyup_by_volexp"] = H.groupby("volexp_q", observed=True).apply(stat)
    out["rising_heavyup_by_upbar_size"] = H.groupby("z_q", observed=True).apply(stat)
    out["rising_heavyup_by_coin"] = H.groupby("coin").apply(stat)
    out["rising_heavyup_by_window"] = H.groupby("w").apply(stat)
    A = E[(E.r1 > 0) & (E.vr >= 1.5) & E.agit.notna()].copy()
    A["volexp_q"] = pd.qcut(A["volexp"], 3, labels=["contracting", "mid", "expanding"])
    out["all_trends_heavyup_by_volexp"] = A.groupby(["trend", "volexp_q"], observed=True).apply(stat)
    return out

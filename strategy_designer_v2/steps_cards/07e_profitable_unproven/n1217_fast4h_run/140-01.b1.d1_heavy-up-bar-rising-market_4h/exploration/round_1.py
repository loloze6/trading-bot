def explore(data):
    import pandas as pd, numpy as np
    out = {}
    # ---------- book on regime days ----------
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
            dd["alloc_prev"] = dd["alloc"].shift(1)
            dd["coin"] = coin; dd["w"] = w
            rows.append(dd)
    D = pd.concat(rows)
    D["year"] = D["day"].dt.year
    drift = D.groupby("coin")["coin_return"].mean()
    R = D[(D["trend_prev"] == "rising")].dropna(subset=["book_return", "coin_return"]).copy()
    R["mkt_part"] = R["alloc_prev"].fillna(0) * R["coin"].map(drift)
    R["timing"] = R["book_return"] - R["mkt_part"]
    tot = R["book_return"].sum()
    out["book_overall_bps_per_coinday"] = pd.Series({
        "mean_book": R["book_return"].mean() * 1e4, "mean_mkt_part": R["mkt_part"].mean() * 1e4,
        "mean_timing": R["timing"].mean() * 1e4, "mean_hold": R["coin_return"].mean() * 1e4,
        "coin_days": len(R), "mean_alloc": R["alloc_prev"].mean()})
    def summ(g):
        return pd.Series({"coin_days": len(g), "book_bps": g["book_return"].mean() * 1e4,
                          "hold_bps": g["coin_return"].mean() * 1e4, "timing_bps": g["timing"].mean() * 1e4,
                          "share_of_book_sum": g["book_return"].sum() / tot,
                          "t_book": g["book_return"].mean() / (g["book_return"].std() / np.sqrt(len(g)))})
    out["book_by_coin"] = R.groupby("coin").apply(summ)
    out["book_by_window"] = R.groupby("w").apply(summ)
    out["book_by_agitation"] = R.groupby("agit_prev").apply(summ)
    # top days concentration
    s = R["book_return"].sort_values(ascending=False)
    out["share_from_top20_coindays"] = s.head(20).sum() / tot
    # ---------- event study on bars ----------
    ev = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            vr = v / v.shift(1).rolling(30).mean()
            r1 = c / c.shift(1) - 1
            f = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "vr": vr, "r1": r1,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "ts": pd.to_datetime(b["timestamp"])})
            for h in [1, 3, 6, 12, 30]:
                f[f"f{h}"] = c.shift(-h) / c - 1
            ev.append(f)
    E = pd.concat(ev, ignore_index=True)
    E["day"] = E["ts"].dt.floor("D")
    res = []
    for h in [1, 3, 6, 12, 30]:
        g = E[E["pos"] % h == 0].dropna(subset=[f"f{h}"])
        dr = g.groupby("coin")[f"f{h}"].mean()
        E[f"u{h}"] = E[f"f{h}"] - E["coin"].map(dr)
        E[f"sd{h}"] = E["coin"].map(g.groupby("coin")[f"f{h}"].std())
    def stat(sub, h):
        sub = sub.copy(); sub["cell"] = sub["pos"] // h
        sub = sub.dropna(subset=[f"u{h}"]).groupby(["coin", "w", "cell"]).head(1)
        n = len(sub)
        if n < 10: return [n, np.nan, np.nan, np.nan]
        u = sub[f"u{h}"]; ds = u.groupby(sub["day"]).sum()
        dsd = (u - u.mean()).groupby(sub["day"]).sum()
        t = u.mean() / (np.sqrt((dsd ** 2).sum()) / n)
        return [n, u.mean() * 100, t, (u / sub[f"sd{h}"]).mean()]
    E["vbin"] = pd.cut(E["vr"], [0, 0.7, 1.0, 1.5, 2.0, 3.0, 1e9], labels=["<0.7", "0.7-1", "1-1.5", "1.5-2", "2-3", "3+"])
    E["dir"] = np.where(E["r1"] > 0, "up", "down")
    tab = []
    for h in [1, 3, 6, 12, 30]:
        for (tr, dr_, vb), sub in E[E["trend"].isin(["rising", "choppy", "falling"])].groupby(["trend", "dir", "vbin"], observed=True):
            if vb in ["<0.7", "0.7-1"] and h != 6: continue
            n, m, t, st = stat(sub, h)
            tab.append({"h": h, "trend": tr, "dir": dr_, "vbin": vb, "n": n, "unusual_%": m, "t": t, "strength": st})
    T = pd.DataFrame(tab)
    out["events_h6"] = T[T.h == 6].set_index(["trend", "dir", "vbin"])[["n", "unusual_%", "t", "strength"]]
    out["events_rising_up_by_h"] = T[(T.trend == "rising") & (T.dir == "up")].set_index(["h", "vbin"])[["n", "unusual_%", "t"]]
    tab2 = []
    for (ag, vb), sub in E[(E.trend == "rising") & (E.dir == "up") & (E.vr >= 1.5)].groupby(["agit", pd.cut(E["vr"], [1.5, 2, 3, 1e9])], observed=True):
        n, m, t, st = stat(sub, 6); tab2.append({"agit": ag, "vbin": str(vb), "n": n, "unusual_%": m, "t": t})
    out["rising_heavyup_by_agit_h6"] = pd.DataFrame(tab2)
    return out

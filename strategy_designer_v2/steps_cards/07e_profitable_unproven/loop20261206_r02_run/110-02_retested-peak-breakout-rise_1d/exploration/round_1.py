def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; trades = data["trades"]
    out = {}
    # coin mean daily return over all windows
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            d = b.groupby("day").last()
            d["bookret_next"] = d["postRebalance_total_value"].shift(-1)
            d["bookret_next"] = d["total_portfolio_value"].shift(-1) / d["postRebalance_total_value"] - 1
            d["coinret_next"] = d["close"].shift(-1) / d["close"] - 1
            d["alloc"] = d["postRebalance_current_allocation"]
            d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            d["raw"] = d.get("debug_info.components.peak_clear.last_history_value")
            cl = d["close"].values
            n = len(cl)
            fw = {}
            for h in (5, 10, 20, 40):
                fw[h] = np.r_[cl[h:] / cl[:-h] - 1, [np.nan] * h] if n > h else np.full(n, np.nan)
                d["f%d" % h] = fw[h]
            # new 90-day closing high and age of prior max
            age = np.full(n, np.nan); newhi = np.zeros(n, bool); dist = np.full(n, np.nan)
            for i in range(1, n):
                lo = max(0, i - 90); prev = cl[lo:i]
                m = prev.max(); dist[i] = cl[i] / m - 1
                if cl[i] > m:
                    newhi[i] = True; age[i] = i - (lo + prev.argmax())
            d["newhi"] = newhi; d["age"] = age; d["dist"] = dist
            d["pos"] = np.arange(n)
            d["coin"] = c; d["win"] = w; d["year"] = d.index.year
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    drift1 = D.groupby("coin")["coinret_next"].mean()
    R = D[D["inreg"] & D["bookret_next"].notna()].copy()
    R["mkt"] = R["alloc"] * R["coin"].map(drift1)
    day = R.groupby("day").agg(book=("bookret_next", "mean"), mkt=("mkt", "mean"), hold=("coinret_next", "mean"))
    out["book_days"] = pd.Series({"days": len(day), "mean_book_bps": day.book.mean()*1e4,
        "mean_market_part_bps": day.mkt.mean()*1e4, "mean_hold_bps": day.hold.mean()*1e4,
        "sharpe": day.book.mean()/day.book.std()*np.sqrt(365),
        "t_book": day.book.mean()/(day.book.std()/np.sqrt(len(day)))})
    out["by_coin"] = R.groupby("coin").agg(coin_days=("bookret_next", "size"), sum_book=("bookret_next", "sum"),
        mean_bps=("bookret_next", lambda x: x.mean()*1e4), hold_bps=("coinret_next", lambda x: x.mean()*1e4),
        avg_alloc=("alloc", "mean"))
    out["by_window"] = R.groupby("win").agg(coin_days=("bookret_next", "size"), sum_book=("bookret_next", "sum"),
        hold_sum=("coinret_next", "sum"))
    out["by_year"] = R.groupby("year").agg(coin_days=("bookret_next", "size"), sum_book=("bookret_next", "sum"),
        hold_sum=("coinret_next", "sum"), avg_alloc=("alloc", "mean"))
    # trades
    T = pd.concat([t.assign(coin=c) for c in trades for t in trades[c].values() if len(t)], ignore_index=True)
    p = T["net_profit_loss_percent"].sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top3": p.head(3).sum(), "top5": p.head(5).sum(),
        "top10": p.head(10).sum(), "win_share": (p > 0).mean(), "median": p.median(),
        "mean_days": T["duration_minutes"].mean()/1440})
    # event study on rising calm days, horizon grids
    drift = {h: {} for h in (5, 10, 20, 40)}
    for h in (5, 10, 20, 40):
        g = D[D["pos"] % h == 0]
        drift[h] = g.groupby("coin")["f%d" % h].mean()
    RC = D[D["inreg"]].copy()
    res = []
    for h in (5, 10, 20, 40):
        RC["cell"] = RC["pos"] // h
        RC["ex"] = RC["f%d" % h] - RC["coin"].map(drift[h])
        for lab, sub in [("newhi90", RC[RC["newhi"]]), ("signal_raw>0", RC[RC["raw"].fillna(0) > 0]),
                         ("all_rc_grid", RC[RC["pos"] % h == 0])]:
            s = sub.dropna(subset=["ex"]).groupby(["coin", "win", "cell"]).first()
            dd = s.groupby("day")["ex"].sum() if "day" in s else s.reset_index().groupby("day")["ex"].sum()
            res.append({"h": h, "set": lab, "cases": len(s), "mean_ex": s["ex"].mean(),
                        "mean_tot": s["f%d" % h].mean(),
                        "t_day": dd.mean()/(dd.std()/np.sqrt(len(dd))) * (len(dd)/len(s)) if len(dd) > 2 else np.nan})
    out["event"] = pd.DataFrame(res)
    # grading by age of cleared peak, new highs 20d
    NH = RC[RC["newhi"]].copy(); NH["ex20"] = NH["f20"] - NH["coin"].map(drift[20])
    NH["cell"] = NH["pos"] // 20
    NH = NH.dropna(subset=["ex20"]).groupby(["coin", "win", "cell"]).first()
    NH["agebin"] = pd.cut(NH["age"], [0, 1, 5, 20, 45, 90])
    out["newhi_by_age"] = NH.groupby("agebin", observed=True)["ex20"].agg(["size", "mean", "median"])
    # all rc days by distance to 90d high
    RC["ex20"] = RC["f20"] - RC["coin"].map(drift[20])
    G = RC[RC["pos"] % 20 == 0].dropna(subset=["ex20", "dist"])
    G["distbin"] = pd.qcut(G["dist"], 5, duplicates="drop")
    out["rc_grid_by_dist"] = G.groupby("distbin", observed=True)["ex20"].agg(["size", "mean", "median"])
    out["share_inpos_newhi"] = pd.Series({"inpos_days": (R["alloc"] > 0).sum(),
        "book_sum_inpos": R.loc[R.alloc > 0, "bookret_next"].sum()})
    return out

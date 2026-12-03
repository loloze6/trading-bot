def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    out = {}
    # --- book on regime days
    rows = []
    for coin, wd in bars.items():
        # coin mean daily return across all windows
        allr = pd.concat([w["close"].pct_change() for w in wd.values()]).dropna()
        mu = allr.mean()
        for win, b in wd.items():
            b = b.reset_index(drop=True).copy()
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            nxt = b["close"].shift(-1) / b["close"] - 1
            bk = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            a = b["postRebalance_current_allocation"].fillna(0)
            rng = b["high"] - b["low"]
            ratio = rng / rng.rolling(20, min_periods=20).mean() - 1
            d = pd.DataFrame({"coin": coin, "win": win, "year": b["year"], "ts": b["timestamp"],
                              "reg": reg, "bk": bk, "gross": a * nxt, "mkt": a * mu, "hold": nxt,
                              "alloc": a, "ratio": ratio, "fc": b["forecast"],
                              "up": (b["close"] > b["open"])})
            rows.append(d[d["reg"]].dropna(subset=["bk"]))
    D = pd.concat(rows)
    D["ts"] = pd.to_datetime(D["ts"]).dt.floor("D")
    day = D.groupby("ts")[["bk", "gross", "mkt", "hold"]].mean()
    out["book_days"] = pd.Series({"n_days": len(day), "book_mean_bps": day.bk.mean()*1e4,
        "gross_mean_bps": day.gross.mean()*1e4, "market_part_bps": day.mkt.mean()*1e4,
        "timing_bps": (day.gross - day.mkt).mean()*1e4, "hold_mean_bps": day.hold.mean()*1e4,
        "book_t": day.bk.mean()/day.bk.std()*np.sqrt(len(day)),
        "top10days_share_of_sum": day.bk.nlargest(10).sum()/day.bk.sum()})
    out["by_coin"] = D.groupby("coin").agg(n=("bk", "size"), book_bps=("bk", lambda x: x.mean()*1e4),
        sum_book=("bk", "sum"), hold_bps=("hold", lambda x: x.mean()*1e4), inpos=("alloc", lambda x: (x != 0).mean()))
    out["by_window"] = D.groupby("win").agg(n=("bk", "size"), sum_book=("bk", "sum"),
        hold_sum=("hold", "sum"))
    out["by_year"] = D.groupby("year").agg(n=("bk", "size"), sum_book=("bk", "sum"), hold_sum=("hold", "sum"))
    # --- forward returns by horizon, grouped by width bins, in regime, non-overlapping grid
    res = []
    for h in [1, 2, 3, 5, 10]:
        recs = []
        for coin, wd in bars.items():
            hr = []
            for win, b in wd.items():
                c = b["close"].reset_index(drop=True)
                hr.append((c.shift(-h) / c - 1).iloc[::h])
            mu = pd.concat(hr).dropna().mean()
            for win, b in wd.items():
                b = b.reset_index(drop=True)
                rng = b["high"] - b["low"]
                ratio = rng / rng.rolling(20, min_periods=20).mean() - 1
                f = b["close"].shift(-h) / b["close"] - 1
                reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
                idx = np.arange(0, len(b), h)
                g = pd.DataFrame({"ex": (f - mu).iloc[idx], "tot": f.iloc[idx], "ratio": ratio.iloc[idx],
                                  "reg": reg.iloc[idx], "up": (b["close"] > b["open"]).iloc[idx],
                                  "ret1": (b["close"]/b["open"]-1).iloc[idx]})
                recs.append(g[g.reg].dropna())
        G = pd.concat(recs)
        G["bin"] = pd.cut(G["ratio"], [-10, -0.3, 0, 0.5, 100], labels=["narrow", "below", "wide", "vwide"])
        for bn, s in G.groupby("bin", observed=True):
            res.append({"h": h, "bin": bn, "n": len(s), "ex_bps": s.ex.mean()*1e4, "tot_bps": s.tot.mean()*1e4,
                        "t": s.ex.mean()/s.ex.std()*np.sqrt(len(s))})
        w = G[G.ratio > 0]
        for up, s in w.groupby("up"):
            res.append({"h": h, "bin": f"wide_up={up}", "n": len(s), "ex_bps": s.ex.mean()*1e4,
                        "tot_bps": s.tot.mean()*1e4, "t": s.ex.mean()/s.ex.std()*np.sqrt(len(s))})
        nw = G[G.ratio <= 0]
        for up, s in nw.groupby("up"):
            res.append({"h": h, "bin": f"narrow_up={up}", "n": len(s), "ex_bps": s.ex.mean()*1e4,
                        "tot_bps": s.tot.mean()*1e4, "t": s.ex.mean()/s.ex.std()*np.sqrt(len(s))})
        res.append({"h": h, "bin": "corr_ratio_ex", "n": len(G), "ex_bps": np.nan, "tot_bps": np.nan,
                    "t": stats.spearmanr(G.ratio, G.ex)[0]})
        res.append({"h": h, "bin": "corr_ret1_ex", "n": len(G), "ex_bps": np.nan, "tot_bps": np.nan,
                    "t": stats.spearmanr(G.ret1, G.ex)[0]})
    out["horizons"] = pd.DataFrame(res)
    return out

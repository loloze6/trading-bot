def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # --- book on regime days: day's last bar regime -> next day's return
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day").tail(1).set_index("day")
            d = days[c][w].copy(); d["day"] = pd.to_datetime(d["day"]).dt.floor("D")
            d = d.set_index("day").sort_index()
            reg = (last["regime_trend"] == "falling") & (last["regime_agitation"] == "agitated")
            d["inreg"] = reg.reindex(d.index).fillna(False).astype(bool)
            d["pos"] = last["postRebalance_current_allocation"].reindex(d.index)
            d["nb"] = d["book_return"].shift(-1); d["nc"] = d["coin_return"].shift(-1)
            d["coin"] = c; d["win"] = w; d["year"] = d.index.year
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    allc = D.groupby("coin")["coin_return"].mean()
    R = D[D["inreg"] & D["nb"].notna()].copy()
    R["drift_part"] = R["pos"] * R["coin"].map(allc)
    daily = R.groupby("day").agg(book=("nb", "mean"), hold=("nc", "mean"), drift=("drift_part", "mean"))
    out["book_days"] = pd.Series({"n_days": len(daily), "book_mean_bps": daily.book.mean()*1e4,
        "hold_mean_bps": daily.hold.mean()*1e4, "drift_part_bps": daily.drift.mean()*1e4,
        "book_t": daily.book.mean()/daily.book.std()*np.sqrt(len(daily)),
        "sharpe": daily.book.mean()/daily.book.std()*np.sqrt(365),
        "hold_sharpe": daily.hold.mean()/daily.hold.std()*np.sqrt(365),
        "mean_pos": R["pos"].mean()})
    out["by_coin"] = R.groupby("coin").agg(coindays=("nb", "size"), book_sum=("nb", "sum"), book_mean_bps=("nb", lambda x: x.mean()*1e4), coin_mean_bps=("nc", lambda x: x.mean()*1e4), pos=("pos", "mean"))
    out["by_win"] = R.groupby(["win"]).agg(coindays=("nb", "size"), book_sum=("nb", "sum"), coin_sum=("nc", "sum"), pos=("pos", "mean"))
    out["by_year"] = R.groupby("year").agg(coindays=("nb", "size"), book_sum=("nb", "sum"), coin_sum=("nc", "sum"))
    s = R["nb"].sort_values(ascending=False)
    out["top_days_share"] = pd.Series({"total": s.sum(), "top5": s.head(5).sum(), "top10": s.head(10).sum(), "top20": s.head(20).sum(), "n": len(s)})
    # --- age, depth, time since low; forward returns on grids
    recs = []
    for c in bars:
        meanh = {}
        for w, b in bars[c].items():
            pass
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            reg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(len(b)); run = 0
            for i in range(len(b)):
                run = run + 1 if reg[i] else 0; age[i] = run
            mx = pd.Series(cl).rolling(90, min_periods=20).max().values
            depth = cl / mx - 1
            low20 = pd.Series(cl).rolling(30, min_periods=10).apply(lambda x: len(x) - 1 - np.argmin(x), raw=True).values
            r20 = pd.Series(cl).pct_change(20).values
            for h in [1, 3, 5, 10, 20]:
                for i in range(0, len(b) - h, h):
                    recs.append((c, w, h, i, reg[i], age[i], depth[i], low20[i], r20[i], cl[i+h]/cl[i]-1))
    G = pd.DataFrame(recs, columns=["coin", "win", "h", "i", "reg", "age", "depth", "since_low", "r20", "ret"])
    G["drift"] = G.groupby(["coin", "h"])["ret"].transform("mean")
    G["ex"] = G["ret"] - G["drift"]
    Rg = G[G.reg].copy()
    res = []
    for h, g in Rg.groupby("h"):
        g = g.copy()
        g["ageq"] = pd.qcut(g["age"].rank(method="first"), 3, labels=["young", "mid", "old"])
        for q, gg in g.groupby("ageq"):
            res.append({"h": h, "age": q, "n": len(gg), "age_mean": gg.age.mean(), "ret_pct": gg.ret.mean()*100, "ex_pct": gg.ex.mean()*100, "t_ex": gg.ex.mean()/gg.ex.std()*np.sqrt(len(gg))})
        res.append({"h": h, "age": "all", "n": len(g), "age_mean": g.age.mean(), "ret_pct": g.ret.mean()*100, "ex_pct": g.ex.mean()*100, "t_ex": g.ex.mean()/g.ex.std()*np.sqrt(len(g))})
    out["age_terciles"] = pd.DataFrame(res)
    cor = []
    for h, g in Rg.groupby("h"):
        for v in ["age", "depth", "since_low", "r20"]:
            gg = g[[v, "ex"]].dropna()
            rho, p = stats.spearmanr(gg[v], gg["ex"])
            cor.append({"h": h, "var": v, "n": len(gg), "spearman": rho, "p": p})
    out["corr"] = pd.DataFrame(cor)
    return out

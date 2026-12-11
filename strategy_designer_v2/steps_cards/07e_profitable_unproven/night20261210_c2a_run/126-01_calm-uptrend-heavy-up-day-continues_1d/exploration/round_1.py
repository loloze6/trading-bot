def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]; days = data["days"]
    rows = []
    coin_mean = {}
    for c in bars:
        allr = []
        for w, b in bars[c].items():
            r = b["close"].pct_change().shift(-1)
            allr.append(r.dropna())
        coin_mean[c] = pd.concat(allr).mean()
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True).copy()
            ts = pd.to_datetime(b["timestamp"])
            nxt = b["close"].shift(-1) / b["close"] - 1
            alloc = b["postRebalance_current_allocation"].fillna(0)
            bv = b["postRebalance_total_value"]
            bret = bv.shift(-1) / bv - 1
            vr = b["volume"] / b["volume"].shift(1).rolling(30).mean()
            up = b["close"] > b["close"].shift(1)
            d1 = b["close"].pct_change()
            reg = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            df = pd.DataFrame({"coin": c, "win": w, "year": ts.dt.year, "i": np.arange(len(b)),
                               "nxt": nxt, "alloc": alloc, "bret": bret, "vr": vr, "up": up, "d1": d1,
                               "reg": reg, "n": len(b)})
            for h in (1, 3, 5, 10, 20):
                df[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["cm"] = A["coin"].map(coin_mean)
    R = A[(A.reg == "rising calm") & A.bret.notna()].copy()
    R["mkt"] = R.alloc * R.cm
    R["timing"] = R.bret - R.mkt
    daily = R.groupby(["win", "i"]) if False else None
    out = {}
    # book per day: mean across coins in regime by timestamp
    R["t"] = A.loc[R.index, "year"].astype(str)
    tot = R.bret.sum()
    out["book_parts"] = pd.Series({"mean_bret_per_coinday": R.bret.mean(), "mean_mkt": R.mkt.mean(),
                                   "mean_timing": R.timing.mean(), "share_in_pos": (R.alloc != 0).mean(),
                                   "coin_days": len(R),
                                   "t_bret": stats.ttest_1samp(R.bret, 0).statistic})
    out["by_coin"] = R.groupby("coin").agg(n=("bret", "size"), sum_bret=("bret", "sum"),
                                         sum_mkt=("mkt", "sum"), inpos=("alloc", lambda x: (x != 0).mean()),
                                         coin_ret_mean=("nxt", "mean"))
    out["by_year"] = R.groupby("year").agg(n=("bret", "size"), sum_bret=("bret", "sum"), sum_mkt=("mkt", "sum"),
                                         coin_ret_mean=("nxt", "mean"))
    out["by_win"] = R.groupby("win").agg(n=("bret", "size"), sum_bret=("bret", "sum")).sort_values("sum_bret")
    # contribution of in-position vs not; top days share
    s = R.bret.sort_values(ascending=False)
    out["top_share"] = pd.Series({"top10_days_sum": s.head(10).sum(), "top30": s.head(30).sum(), "total": tot})
    # forward returns by group, non-overlapping grid, all regimes
    res = []
    for h in (1, 3, 5, 10, 20):
        G = A[(A.i % h == 0) & A[f"f{h}"].notna() & A.vr.notna()].copy()
        G["ex"] = G[f"f{h}"] - G.coin.map(lambda c: 0) 
        # coin mean h-return over grid
        cmh = G.groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G.coin.map(cmh)
        G["grp"] = np.where(~G.up, "down", np.where(G.vr > 1, "up_heavy", "up_light"))
        for (rg, gp), x in G.groupby(["reg", "grp"]):
            if rg not in ("rising calm", "rising agitated", "choppy calm", "falling calm"): continue
            if len(x) < 10: continue
            res.append({"h": h, "reg": rg, "grp": gp, "n": len(x), "mean_ex": x.ex.mean(),
                        "t": x.ex.mean() / (x.ex.std() / np.sqrt(len(x)))})
    out["fwd_by_group"] = pd.DataFrame(res).set_index(["h", "reg", "grp"])
    # in rising calm: graded by vr quartile among up days, and by d1 quartile, 5d grid
    res2 = []
    for h in (3, 5, 10):
        G = A[(A.i % h == 0) & A[f"f{h}"].notna() & A.vr.notna() & (A.reg == "rising calm")].copy()
        G["ex"] = G[f"f{h}"] - G.coin.map(A[(A.i % h == 0)].groupby("coin")[f"f{h}"].mean())
        U = G[G.up].copy()
        U["vq"] = pd.qcut(U.vr, 4, labels=False)
        U["dq"] = pd.qcut(U.d1, 4, labels=False)
        for q, x in U.groupby("vq"):
            res2.append({"h": h, "by": "vr", "q": q, "n": len(x), "mean": x.ex.mean(), "t": x.ex.mean()/(x.ex.std()/np.sqrt(len(x)))})
        for q, x in U.groupby("dq"):
            res2.append({"h": h, "by": "d1", "q": q, "n": len(x), "mean": x.ex.mean(), "t": x.ex.mean()/(x.ex.std()/np.sqrt(len(x)))})
        x = G[~G.up]
        res2.append({"h": h, "by": "down", "q": -1, "n": len(x), "mean": x.ex.mean(), "t": x.ex.mean()/(x.ex.std()/np.sqrt(len(x)))})
    out["rc_graded"] = pd.DataFrame(res2).set_index(["h", "by", "q"])
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True).copy()
            ts = pd.to_datetime(b["timestamp"])
            bv = b["postRebalance_total_value"]
            df = pd.DataFrame({"coin": c, "win": w, "year": ts.dt.year, "day": ts.dt.floor("D"), "i": np.arange(len(b)),
                               "alloc": b["postRebalance_current_allocation"].fillna(0),
                               "bret": bv.shift(-1) / bv - 1,
                               "nxt": b["close"].shift(-1) / b["close"] - 1,
                               "vr": b["volume"] / b["volume"].shift(1).rolling(30).mean(),
                               "d1": b["close"].pct_change(),
                               "r20": b["close"] / b["close"].shift(20) - 1,
                               "rng": (b["high"] - b["low"]) / b["close"],
                               "clpos": (b["close"] - b["low"]) / (b["high"] - b["low"]),
                               "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)})
            df["rng_rel"] = df["rng"] / df["rng"].shift(1).rolling(30).mean()
            df["sd30"] = df["d1"].shift(1).rolling(30).std()
            df["d1z"] = df["d1"] / df["sd30"]
            for h in (5, 10, 20):
                df[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    R = A[(A.reg == "rising calm") & A.bret.notna()].copy()
    # daily book
    def book(X):
        d = X.groupby(["win", "day"]).bret.mean()
        return pd.Series({"days": len(d), "mean": d.mean(), "sharpe": d.mean() / d.std() * np.sqrt(365),
                          "t": d.mean() / (d.std() / np.sqrt(len(d)))})
    out["book_variants"] = pd.DataFrame({"all": book(R), "ex_ETH": book(R[R.coin != "ETHUSD"]),
                                         "ex_w4": book(R[R.win != "w4"]), "ex_2017": book(R[R.year != 2017]),
                                         "ETH_only": book(R[R.coin == "ETHUSD"]),
                                         "ex_ETH_2017": book(R[(R.coin != "ETHUSD") & (R.year != 2017)])}).T
    # grid cases in rising calm, h=5,10,20: OLS of excess on standardized features among up days
    res = []
    for h in (5, 10, 20):
        cmh = A[(A.i % h == 0)].groupby("coin")[f"f{h}"].mean()
        G = A[(A.i % h == 0) & A[f"f{h}"].notna() & A.vr.notna() & A.d1z.notna() & (A.reg == "rising calm")].copy()
        G["ex"] = G[f"f{h}"] - G.coin.map(cmh)
        for subset, X in (("all", G), ("up", G[G.d1 > 0])):
            for f in ("d1z", "vr", "rng_rel", "clpos", "r20"):
                x = X[[f, "ex"]].dropna()
                if len(x) < 15: continue
                r, p = stats.spearmanr(x[f], x["ex"])
                res.append({"h": h, "set": subset, "feat": f, "n": len(x), "spearman": r, "p": p})
        # tercile of d1z among all days
        G["dq"] = pd.qcut(G.d1z, 3, labels=False)
        for q, x in G.groupby("dq"):
            res.append({"h": h, "set": "d1z_terc", "feat": str(q), "n": len(x), "spearman": x.ex.mean(),
                        "p": x.ex.mean() / (x.ex.std() / np.sqrt(len(x)))})
    out["features"] = pd.DataFrame(res).set_index(["h", "set", "feat"])
    # same in rising agitated for d1z terciles at 5 and 10
    res = []
    for rg in ("rising agitated", "choppy calm", "falling calm"):
        for h in (5, 10):
            cmh = A[(A.i % h == 0)].groupby("coin")[f"f{h}"].mean()
            G = A[(A.i % h == 0) & A[f"f{h}"].notna() & A.d1z.notna() & (A.reg == rg)].copy()
            G["ex"] = G[f"f{h}"] - G.coin.map(cmh)
            r, p = stats.spearmanr(G.d1z, G.ex)
            res.append({"reg": rg, "h": h, "n": len(G), "spearman_d1z": r, "p": p})
    out["d1z_other_regimes"] = pd.DataFrame(res)
    # book: which days earn - by the entry day's d1z and vr among in-position coin-days
    P = R[R.alloc != 0].copy()
    P["vq"] = pd.qcut(P.vr, 3, labels=False, duplicates="drop")
    out["inpos_by_vr_terc"] = P.groupby("vq").agg(n=("bret", "size"), mean=("bret", "mean"), coin_nxt=("nxt", "mean"))
    out["inpos_by_year"] = P.groupby("year").agg(n=("bret", "size"), mean=("bret", "mean"), coin_nxt=("nxt", "mean"))
    out["rc_coin_drift_vs_all"] = pd.Series({"rc_nxt_mean": R.nxt.mean(), "all_nxt_mean": A.nxt.mean(),
                                             "inpos_nxt_mean": P.nxt.mean(), "outpos_rc_nxt": R[R.alloc == 0].nxt.mean()})
    return out

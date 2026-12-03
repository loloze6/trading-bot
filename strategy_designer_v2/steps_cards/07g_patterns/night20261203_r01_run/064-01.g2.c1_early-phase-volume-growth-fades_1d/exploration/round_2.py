def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "fwd5": c.shift(-5)/c - 1, "fwd10": c.shift(-10)/c - 1, "fwd3": c.shift(-3)/c - 1,
                "ret5": c/c.shift(5) - 1, "ret10": c/c.shift(10) - 1,
                "dist_hi20": c/h.rolling(20).max() - 1,
                "dist_hi10": c/h.rolling(10).max() - 1,
                "volg": np.log(v.rolling(30).mean()/v.shift(30).rolling(30).mean()),
                "vol20": r1.rolling(20).std(),
                "ra": (b["regime_trend"]=="rising") & (b["regime_agitation"]=="agitated"),
                "pos": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
                "wnum": int(str(w).lstrip("w")),
            })
            f["ret5z"] = f["ret5"]/(f["vol20"]*np.sqrt(5))
            f["dhz"] = f["dist_hi20"]/f["vol20"]
            n = np.arange(len(f))
            f["g5"] = n % 5 == 0; f["g10"] = n % 10 == 0; f["g3"] = n % 3 == 0
            rows.append(f)
    P = pd.concat(rows, ignore_index=True)
    out = {}
    def tday(X, col):
        d = X.groupby(X["ts"].dt.floor("D"))[col].sum()
        return d.mean()/(d.std()/np.sqrt(len(d))), len(d)
    res = []
    for hz, g in [("fwd3","g3"),("fwd5","g5"),("fwd10","g10")]:
        G = P[P[g] & P[hz].notna()]
        drift = G.groupby("coin")[hz].mean()
        R = G[G.ra].copy(); R["ex"] = R[hz] - R["coin"].map(drift)
        for ft in ["ret5","ret10","ret5z","dist_hi20","dist_hi10","dhz","volg"]:
            X = R[[ft,"ex","ts","coin","wnum"]].dropna().copy()
            X["z"] = X.groupby("coin")[ft].transform(lambda s: (s-s.mean())/s.std())
            X["val"] = X["z"]*X["ex"]
            t, nd = tday(X, "val")
            early = X[X.wnum<=12]; late = X[X.wnum>12]
            te,_ = tday(early,"val") if len(early)>5 else (np.nan,0)
            tl,_ = tday(late,"val") if len(late)>5 else (np.nan,0)
            lo = X[X.z < -0.43]
            tlo, ndlo = tday(lo,"ex")
            res.append({"hz":hz,"feat":ft,"n":len(X),"days":nd,"mean_zex":X.val.mean(),"t":t,"t_early":te,"t_late":tl,
                        "lo_mean_ex":lo.ex.mean(),"lo_t":tlo,"lo_days":ndlo,"spear":stats.spearmanr(X[ft],X["ex"])[0]})
    out["graded_short_candidates"] = pd.DataFrame(res)
    # by coin for ret5 and dist_hi20 at 5 bars
    G = P[P.g5 & P.fwd5.notna()]
    drift = G.groupby("coin")["fwd5"].mean()
    R = G[G.ra].copy(); R["ex"] = R.fwd5 - R.coin.map(drift)
    out["spear_by_coin_ret5_dhi20"] = R.groupby("coin").apply(lambda X: pd.Series({
        "n": len(X), "sp_ret5": stats.spearmanr(X.ret5, X.ex, nan_policy="omit")[0],
        "sp_dhi20": stats.spearmanr(X.dist_hi20, X.ex, nan_policy="omit")[0]}))
    # book: daily returns on RA days by position sign
    D = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            D.append(pd.DataFrame({"pos": b["postRebalance_current_allocation"].astype(float),
                                   "nx": c.shift(-1)/c-1,
                                   "ra": (b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")}))
    D = pd.concat(D); D = D[D.ra & D.nx.notna()]
    D["side"] = np.sign(D.pos)
    out["book_by_side"] = D.groupby("side").agg(n=("nx","count"), coin_next=("nx","mean"), pnl=("pos", "mean"))
    D["g"] = D.pos*D.nx
    out["book_gain_by_side"] = D.groupby("side")["g"].agg(["sum","mean"])
    return out

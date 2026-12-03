def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "fwd5": c.shift(-5)/c - 1,
                "fwd1": c.shift(-1)/c - 1,
                "ret5": c/c.shift(5) - 1,
                "ret20": c/c.shift(20) - 1,
                "ret1": r1,
                "volg": np.log(v.rolling(30).mean()/v.shift(30).rolling(30).mean()),
                "volg5": np.log(v.rolling(5).mean()/v.shift(5).rolling(20).mean()),
                "vol20": r1.rolling(20).std(),
                "range1": (h-l)/c,
                "clv": (c-l)/(h-l).replace(0,np.nan),
                "dist_hi20": c/h.rolling(20).max() - 1,
                "ra": (b["regime_trend"]=="rising") & (b["regime_agitation"]=="agitated"),
                "pos": b["postRebalance_current_allocation"].astype(float),
            })
            f["gp"] = np.arange(len(f)) % 5 == 0
            # age in rising agitated inside window
            age = []; a = 0
            for x in f["ra"]:
                a = a+1 if x else 0; age.append(a)
            f["ra_age"] = age
            f["range_rel"] = f["range1"]/f["range1"].rolling(20).mean()
            rows.append(f)
    P = pd.concat(rows, ignore_index=True)
    # coin drift over 5 bars (grid, all windows)
    G = P[P.gp & P.fwd5.notna()]
    drift = G.groupby("coin")["fwd5"].mean()
    sd = G.groupby("coin")["fwd5"].std()
    R = G[G.ra].copy()
    R["ex"] = R["fwd5"] - R["coin"].map(drift)
    R["day"] = R["ts"].dt.floor("D")
    out = {}
    out["n_cases_ra"] = len(R); out["n_days"] = R["day"].nunique()
    out["mean_ex_ra"] = R["ex"].mean()
    dsum = R.groupby("day")["ex"].sum(); out["t_ex_ra_byday"] = dsum.mean()/(dsum.std()/np.sqrt(len(dsum)))
    out["share_ra_of_bars"] = P["ra"].mean()
    feats = ["ret1","ret5","ret20","volg","volg5","vol20","range_rel","clv","dist_hi20","ra_age"]
    tab = []
    for ft in feats:
        X = R[[ft,"ex","day","coin"]].dropna()
        X["q"] = X.groupby("coin")[ft].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=False) if len(s)>=6 else np.nan)
        X = X.dropna()
        rc, rp = stats.spearmanr(X[ft], X["ex"])
        def tq(q):
            d = X[X.q==q].groupby("day")["ex"].sum()
            return d.mean()/(d.std()/np.sqrt(len(d))) if len(d)>2 else np.nan
        tab.append({"feat":ft,"n":len(X),"spear":rc,"p":rp,
                    "lo_mean":X[X.q==0].ex.mean(),"mid_mean":X[X.q==1].ex.mean(),"hi_mean":X[X.q==2].ex.mean(),
                    "t_lo":tq(0),"t_hi":tq(2)})
    out["tercile_by_feat"] = pd.DataFrame(tab)
    R["wd"] = R["ts"].dt.weekday
    out["by_weekday"] = R.groupby("wd")["ex"].agg(["count","mean"])
    R["yr"] = R["ts"].dt.year
    out["by_year"] = R.groupby("yr")["ex"].agg(["count","mean"])
    out["by_coin"] = R.groupby("coin")["ex"].agg(["count","mean"])
    # daily: next-day returns all RA bars by ret1 bucket (overlapping info only)
    A = P[P.ra & P.fwd1.notna()].copy()
    A["b"] = pd.qcut(A["ret1"].rank(method="first"), 5, labels=False)
    out["RA_fwd1_by_ret1_quintile"] = A.groupby("b").agg(n=("fwd1","count"), ret1=("ret1","mean"), fwd1=("fwd1","mean"))
    return out

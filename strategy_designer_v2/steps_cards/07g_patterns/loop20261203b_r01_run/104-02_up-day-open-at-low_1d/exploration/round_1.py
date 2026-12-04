def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 10:
                continue
            c = b["close"].values; o = b["open"].values; hi = b["high"].values; lo = b["low"].values
            n = len(b)
            rng = np.where(hi - lo > 0, hi - lo, np.nan)
            ret1 = pd.Series(c).pct_change().values
            fwd = np.full(n, np.nan)
            fwd[:n-H] = c[H:] / c[:n-H] - 1
            fwd1 = np.full(n, np.nan); fwd1[:n-1] = c[1:] / c[:n-1] - 1
            r3p = np.full(n, np.nan); r3p[3:] = c[3:] / c[:-3] - 1
            r10p = np.full(n, np.nan); r10p[10:] = c[10:] / c[:-10] - 1
            absr = pd.Series(np.abs(ret1))
            vol20 = absr.rolling(20, min_periods=10).mean().values
            rngr = pd.Series(rng / c).rolling(20, min_periods=10).mean().values
            hi10 = pd.Series(hi).rolling(10, min_periods=5).max().values
            lo10 = pd.Series(lo).rolling(10, min_periods=5).min().values
            pos10 = (c - lo10) / np.where(hi10 - lo10 > 0, hi10 - lo10, np.nan)
            vrel = (b["volume"] / b["volume"].rolling(20, min_periods=10).mean()).values
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "grid": (np.arange(n) % H == 0),
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "up": c > o, "ret1": ret1, "ret1z": ret1 / vol20,
                "openlow": (o - lo) / rng, "closeloc": (c - lo) / rng,
                "rngrel": (rng / c) / rngr, "r3p": r3p, "r10p": r10p, "pos10": pos10,
                "vrel": vrel, "fwd": fwd, "fwd1": fwd1,
                "wd": ts.dt.weekday.values, "year": ts.dt.year.values,
                "alloc": b["postRebalance_current_allocation"].values,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # normal drift per coin, all windows, grid
    g = d[d.grid & d.fwd.notna()]
    drift = g.groupby("coin")["fwd"].mean()
    usual = g.groupby("coin")["fwd"].std()
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    d["exz"] = d["ex"] / d["coin"].map(usual)
    ca = d[d.ca & d.grid & d.ex.notna()].copy()
    out = {}
    out["n ca grid cases"] = len(ca)
    out["ca mean ex, t"] = f"{ca.ex.mean():.4f} t={stats.ttest_1samp(ca.ex,0).statistic:.2f}"
    def quint(col, sub=ca, q=5):
        s = sub[sub[col].notna()].copy()
        s["qq"] = pd.qcut(s[col].rank(method="first"), q, labels=False)
        r = s.groupby("qq").agg(lo=(col, "min"), hi=(col, "max"), n=("ex", "size"),
                                mean_ex=("ex", "mean"), mean_fwd=("fwd", "mean"),
                                t=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
        return r.round(4)
    out["ex by ret1z"] = quint("ret1z")
    out["ex by r3p"] = quint("r3p")
    out["ex by r10p"] = quint("r10p")
    out["ex by pos10"] = quint("pos10")
    out["ex by rngrel"] = quint("rngrel")
    out["ex by vrel"] = quint("vrel")
    out["ex by closeloc"] = quint("closeloc")
    out["ex by openlow up days"] = quint("openlow", ca[ca.up])
    out["ex by weekday"] = ca.groupby("wd")["ex"].agg(["size", "mean"]).round(4)
    out["ex by year"] = ca.groupby("year")["ex"].agg(["size", "mean"]).round(4)
    out["ex by coin"] = ca.groupby("coin")["ex"].agg(["size", "mean"]).round(4)
    # held vs flat
    out["ex by in position"] = ca.groupby(ca.alloc.abs() > 0)["ex"].agg(["size", "mean"]).round(4)
    return out

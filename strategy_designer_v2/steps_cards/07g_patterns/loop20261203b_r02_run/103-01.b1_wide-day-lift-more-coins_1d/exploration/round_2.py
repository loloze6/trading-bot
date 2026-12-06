def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    def tday(s, d):
        s = pd.Series(np.asarray(s, float)); d = pd.Series(np.asarray(d))
        n = len(s); m = s.mean()
        dev = (s - m).groupby(d.values).sum()
        D = len(dev)
        if D < 3: return np.nan
        se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
        return m / se
    res = []
    for H in [1, 2, 3, 5]:
        rows = []; drift = {}
        for coin, wins in data["bars"].items():
            allr = []
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"]; rng = b["high"] - b["low"]
                f = pd.DataFrame({"coin": coin, "win": w,
                    "ts": pd.to_datetime(b["timestamp"]),
                    "rr": rng / rng.rolling(20, min_periods=20).mean() - 1,
                    "rr60": rng / rng.rolling(60, min_periods=60).mean() - 1,
                    "up": (c > b["open"]),
                    "fwd": c.shift(-H) / c - 1,
                    "inreg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
                    "pos": np.arange(len(b))})
                g = f[f["pos"] % H == 0]
                allr.append(g["fwd"].dropna()); rows.append(g)
            drift[coin] = pd.concat(allr).mean()
        df = pd.concat(rows)
        df["ex"] = df["fwd"] - df["coin"].map(drift)
        df["day"] = df["ts"].dt.floor("D")
        r = df[df["inreg"]].dropna(subset=["ex", "rr"])
        rho, p = stats.spearmanr(r["rr"], r["ex"])
        qq = pd.qcut(r["rr"].rank(method="first"), 3, labels=False)
        lo = r[qq == 0]; hi = r[qq == 2]
        res.append({"H": H, "n": len(r), "days": r["day"].nunique(), "rho": rho, "p": p,
                    "low_mean": lo["ex"].mean(), "t_low": tday(lo["ex"], lo["day"]),
                    "mid_mean": r[qq == 1]["ex"].mean(),
                    "high_mean": hi["ex"].mean(), "t_high": tday(hi["ex"], hi["day"]),
                    "high_total": hi["fwd"].mean(), "t_high_total": tday(hi["fwd"], hi["day"])})
        if H == 1:
            r = r.assign(t3=qq)
            out["H1_tercile_by_window"] = r.groupby(["win", "t3"])["ex"].mean().unstack()
            out["H1_tercile_by_coin"] = r.groupby(["coin", "t3"])["ex"].mean().unstack()
            out["H1_tercile_by_daydir"] = r.groupby(["up", "t3"])["ex"].agg(["count", "mean"])
            r2 = r.dropna(subset=["rr60"])
            out["H1_rr60_rho"] = pd.Series(stats.spearmanr(r2["rr60"], r2["ex"]), index=["rho", "p"])
            # outside regime
            o = df[~df["inreg"]].dropna(subset=["ex", "rr"])
            out["H1_outside_rho"] = pd.Series(stats.spearmanr(o["rr"], o["ex"]), index=["rho", "p"])
    out["by_horizon"] = pd.DataFrame(res).set_index("H")
    # book daily in regime: gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin))
    D = pd.concat(dd)
    out["book_days"] = pd.Series({"n": D["book_return"].notna().sum(),
                                  "mean_book": D["book_return"].mean(),
                                  "mean_coin": D["coin_return"].mean()})
    return out

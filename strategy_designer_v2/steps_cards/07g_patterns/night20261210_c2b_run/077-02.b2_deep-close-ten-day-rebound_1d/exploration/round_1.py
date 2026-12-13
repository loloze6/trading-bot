def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            r = c.pct_change()
            sd20 = r.rolling(20, min_periods=15).std()
            hh20 = h.rolling(20, min_periods=15).max()
            depth = (c - hh20) / hh20 / sd20
            ret5 = c / c.shift(5) - 1
            ret20 = c / c.shift(20) - 1
            ll20 = l.rolling(20, min_periods=15).min()
            pos = (c - ll20) / (hh20 - ll20)
            rng = (h - l) / c
            clv = (c - l) / (h - l)
            volratio = r.rolling(5).std() / sd20
            df = pd.DataFrame({
                "coin": coin, "win": w, "i": np.arange(len(b)),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "depth": depth, "ret1": r, "ret5": ret5 / sd20, "ret20": ret20,
                "pos": pos, "rng_z": rng / sd20, "clv": clv, "volratio": volratio,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday, "sd20": sd20,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
            })
            for H in (1, 3, 5, 10):
                df[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # coin mean per horizon over all grid
    for H in (3, 5, 10):
        g = A[(A["i"] % H == 0)].dropna(subset=[f"f{H}"])
        cm = g.groupby("coin")[f"f{H}"].mean()
        A[f"x{H}"] = A[f"f{H}"] - A["coin"].map(cm)
    F = A[A["fa"]].copy()
    out["fa_count_by_coin"] = F.groupby("coin").size()
    res = []
    for feat in ["depth", "ret1", "ret5", "ret20", "pos", "rng_z", "clv", "volratio", "sd20"]:
        for H in (3, 5, 10):
            g = F[(F["i"] % H == 0)].dropna(subset=[feat, f"x{H}"])
            if len(g) < 30: continue
            q = pd.qcut(g[feat].rank(method="first"), 3, labels=["lo", "mid", "hi"])
            m = g.groupby(q)[f"x{H}"].mean()
            rho, p = stats.spearmanr(g[feat], g[f"x{H}"])
            t = stats.ttest_ind(g.loc[q == "hi", f"x{H}"], g.loc[q == "lo", f"x{H}"], equal_var=False)
            res.append({"feat": feat, "H": H, "n": len(g), "lo": m["lo"], "mid": m["mid"], "hi": m["hi"],
                        "rho": rho, "p": p, "t_hi_lo": t.statistic})
    out["features_tercile_excess"] = pd.DataFrame(res).round(4)
    g = F[F["i"] % 5 == 0].dropna(subset=["x5"])
    out["wd_x5"] = g.groupby("wd")["x5"].agg(["mean", "count"]).round(4)
    out["year_x10"] = F[F["i"] % 10 == 0].groupby("year")["x10"].agg(["mean", "count"]).round(4)
    out["win_x10"] = F[F["i"] % 10 == 0].groupby("win")["x10"].agg(["mean", "count"]).round(4)
    # book: daily return in regime
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            d = data["days"][coin][w].copy()
            d["fa"] = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values[:len(d)] if len(d) == len(b) else np.nan
            d["coin"] = coin; d["win"] = w
            dd.append(d)
    D = pd.concat(dd, ignore_index=True)
    D["nextbook"] = D.groupby(["coin", "win"])["book_return"].shift(-1)
    D["nextcoin"] = D.groupby(["coin", "win"])["coin_return"].shift(-1)
    Df = D[D["fa"] == True]
    out["book_in_regime"] = pd.Series({"n": len(Df), "book_mean": Df["nextbook"].mean(), "coin_mean": Df["nextcoin"].mean(),
                                      "book_q01": Df["nextbook"].quantile(0.01), "book_q99": Df["nextbook"].quantile(0.99)})
    return out

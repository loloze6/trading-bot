def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r = c.pct_change()
            sd20 = r.rolling(20, min_periods=15).std()
            sd90 = r.rolling(90, min_periods=60).std()
            hh20 = h.rolling(20, min_periods=15).max()
            df = pd.DataFrame({
                "coin": coin, "win": w, "i": np.arange(len(b)),
                "fa": ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values,
                "depth": ((c - hh20) / hh20 / sd20).values,
                "rng_z": ((h - l) / c / sd20).values,
                "rng5_z": (((h - l) / c).rolling(5).mean() / sd20).values,
                "sd20": sd20.values, "sdratio": (sd20 / sd90).values,
                "ret1z": (r / sd20).values,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
            })
            for H in (5, 10):
                df[f"f{H}"] = (c.shift(-H) / c - 1).values
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for H in (5, 10):
        g = A[(A["i"] % H == 0)].dropna(subset=[f"f{H}"])
        cm = g.groupby("coin")[f"f{H}"].mean()
        A[f"x{H}"] = A[f"f{H}"] - A["coin"].map(cm)
    F = A[A["fa"]].copy()
    out = {}
    # robustness across grid offsets: spearman per offset
    res = []
    for feat in ["rng_z", "rng5_z", "sd20", "sdratio", "ret1z", "depth"]:
        for H in (5, 10):
            for off in range(H):
                g = F[(F["i"] % H == off)].dropna(subset=[feat, f"x{H}"])
                if len(g) < 20: continue
                rho, p = stats.spearmanr(g[feat], g[f"x{H}"])
                sl = stats.linregress(g[feat], g[f"x{H}"])
                res.append({"feat": feat, "H": H, "off": off, "n": len(g), "rho": rho, "t_slope": sl.slope / sl.stderr})
    R = pd.DataFrame(res)
    out["offset_summary"] = R.groupby(["feat", "H"]).agg(n=("n", "mean"), rho_mean=("rho", "mean"),
                                                         t_mean=("t_slope", "mean"), share_pos=("rho", lambda s: (s > 0).mean()),
                                                         t_min=("t_slope", "min"), t_max=("t_slope", "max")).round(3)
    # rng_z terciles by coin at H10 using all offsets (overlapping, info only)
    g = F.dropna(subset=["rng_z", "x10"])
    q = pd.qcut(g["rng_z"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["rngz_x10_by_coin_overlap"] = g.groupby(["coin", q])["x10"].mean().unstack().round(4)
    # day-clustered style: per-day mean of hi minus lo on the 10-grid offset 0
    # book largest days
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            d = data["days"][coin][w].copy().reset_index(drop=True)
            if len(d) != len(b): continue
            d["fa"] = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            d["alloc"] = b["postRebalance_current_allocation"].astype(float).values
            d["coin"] = coin
            d["nb"] = d["book_return"].shift(-1); d["nc"] = d["coin_return"].shift(-1)
            d["r1"] = d["coin_return"]
            dd.append(d)
    D = pd.concat(dd, ignore_index=True)
    Df = D[D["fa"]].dropna(subset=["nb"])
    k = max(1, int(len(Df) * 0.05))
    top = Df.nlargest(k, "nb"); bot = Df.nsmallest(k, "nb")
    out["book_extremes"] = pd.DataFrame({"top_prev_r1": [top["r1"].mean()], "bot_prev_r1": [bot["r1"].mean()],
                                         "top_alloc": [top["alloc"].mean()], "bot_alloc": [bot["alloc"].mean()],
                                         "all_prev_r1": [Df["r1"].mean()], "k": [k]}).round(4)
    # next-day coin return after large down days in regime
    Df2 = D[D["fa"]].dropna(subset=["nc", "r1"])
    q2 = pd.qcut(Df2["r1"].rank(method="first"), 5, labels=False)
    out["nextday_by_r1_quintile"] = Df2.groupby(q2)["nc"].agg(["mean", "count"]).round(4)
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(60, min_periods=20).std()
            d = c.diff()
            loss = (-d).clip(lower=0)
            top2 = loss.rolling(10).apply(lambda x: np.sort(x)[-2:].sum(), raw=True)
            fall = c.shift(10) - c
            last2fall = c.shift(2) - c
            idxworst = r1.rolling(10).apply(lambda x: 9 - np.nanargmin(x), raw=True)
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "fallen": fall > 0,
                "share": np.where(fall > 0, top2 / fall, np.nan),
                "recent_share": np.where(fall > 0, last2fall / fall, np.nan),
                "dsw": idxworst,
                "z1": r1 / vol,
                "z2": (c / c.shift(2) - 1) / (vol * np.sqrt(2)),
                "ret10": c / c.shift(10) - 1,
            })
            for h in (2, 3, 5):
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"g{h}"] = (df["pos"] % h == 0)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for h in (2, 3, 5):
        m = A[A[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(m)
    R = A[A["fa"]].copy()
    out = {}
    def tab(df, key):
        res = {}
        for h in (2, 3, 5):
            g = df[df[f"g{h}"]].dropna(subset=[f"x{h}", key])
            gg = g.groupby(key, observed=True)[f"x{h}"]
            res[f"mean_x{h}"] = gg.mean()
            res[f"t{h}"] = gg.mean() / (gg.std() / np.sqrt(gg.count()))
            res[f"n{h}"] = gg.count()
        return pd.DataFrame(res)
    def sp(df, v):
        res = {}
        for h in (2, 3, 5):
            g = df[df[f"g{h}"]].dropna(subset=[f"x{h}", v])
            r, p = stats.spearmanr(g[v], g[f"x{h}"])
            res[f"h{h}"] = f"rho {r:.3f} p {p:.3f} n {len(g)}"
        return pd.Series(res)
    R["z2_q"] = pd.qcut(R["z2"], 5, labels=False)
    out["regime_by_2day_return_z_quintile(0=sharpest fall)"] = tab(R, "z2_q")
    out["z2_q_bounds"] = R.groupby("z2_q")["z2"].agg(["min", "median", "max"])
    R["z1_q"] = pd.qcut(R["z1"], 5, labels=False)
    out["regime_by_1day_return_z_quintile(0=sharpest fall)"] = tab(R, "z1_q")
    F = R[R["fallen"]].copy()
    F["rs_q"] = pd.qcut(F["recent_share"], 4, labels=False, duplicates="drop")
    out["fallen_by_last2day_share_of_10d_fall_q"] = tab(F, "rs_q")
    out["rs_q_bounds"] = F.groupby("rs_q")["recent_share"].agg(["min", "median", "max"])
    out["spearman_z2_regime"] = sp(R, "z2")
    out["spearman_z1_regime"] = sp(R, "z1")
    out["spearman_recent_share_fallen"] = sp(F, "recent_share")
    F["fresh"] = np.where(F["dsw"] <= 1, "worst in last 2d", "worst older")
    F["share_hi"] = np.where(F["share"] >= F["share"].median(), "hi share", "lo share")
    F["cell"] = F["fresh"] + " / " + F["share_hi"]
    out["fresh_x_share"] = tab(F, "cell")
    # sharpest 2-day fall: by coin and year at h3
    S = R[R["z2_q"] == 0]
    g = S[S["g3"]].dropna(subset=["x3"])
    out["sharp2d_by_coin_x3"] = g.groupby("coin")["x3"].agg(["mean", "count"])
    out["sharp2d_by_year_x3"] = g.groupby("year")["x3"].agg(["mean", "count"])
    # pooled across all offsets (overlapping, info only) sharp2d vs rest at h3
    for q in range(5):
        v = R[R["z2_q"] == q]["x3"].dropna()
        out[f"all_bars_z2q{q}_x3"] = f"{v.mean():.4f} n{len(v)}"
    return out

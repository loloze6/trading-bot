def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            d = c.diff()
            loss = (-d).clip(lower=0)
            top2 = loss.rolling(10).apply(lambda x: np.sort(x)[-2:].sum(), raw=True)
            fall = c.shift(10) - c
            r1 = c.pct_change()
            worst1 = r1.rolling(10).min()
            idxworst = r1.rolling(10).apply(lambda x: 9 - np.nanargmin(x), raw=True)
            vol = r1.rolling(60, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "share": np.where(fall > 0, top2 / fall, np.nan),
                "ret10": c / c.shift(10) - 1,
                "worst_z": worst1 / vol,
                "days_since_worst": idxworst,
                "r1": r1 / vol,
                "fc": b["forecast"],
            })
            for h in (1, 3, 5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"g{h}"] = (df["pos"] % h == 0)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    # coin mean h-return on grid over all windows
    for h in (1, 3, 5, 10):
        m = A[A[f"g{h}"]].groupby("coin")[f"f{h}"].mean()
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(m)
    out = {}
    R = A[A["fa"]]
    F = R[R["share"].notna()].copy()
    F["share_q"] = pd.qcut(F["share"], 5, labels=False, duplicates="drop")
    F["depth_q"] = pd.qcut(F["ret10"], 5, labels=False)
    F["worstz_q"] = pd.qcut(F["worst_z"], 5, labels=False)
    def tab(key):
        res = {}
        for h in (1, 3, 5, 10):
            g = F[F[f"g{h}"]].dropna(subset=[f"x{h}"])
            gg = g.groupby(key)[f"x{h}"]
            res[f"mean_x{h}"] = gg.mean()
            res[f"t{h}"] = gg.mean() / (gg.std() / np.sqrt(gg.count()))
            res[f"n{h}"] = gg.count()
        return pd.DataFrame(res)
    out["by_share_quintile"] = tab("share_q")
    out["share_q_bounds"] = F.groupby("share_q")["share"].agg(["min", "median", "max"])
    out["by_depth_quintile(0=deepest)"] = tab("depth_q")
    out["by_worstday_z_quintile(0=most violent)"] = tab("worstz_q")
    F["recent"] = pd.cut(F["days_since_worst"], [-1, 1, 4, 10], labels=["0-1", "2-4", "5-9"])
    out["by_days_since_worst"] = tab("recent")
    # regime baseline: not fallen
    NF = R[R["share"].isna()]
    for h in (1, 3, 5, 10):
        g = NF[NF[f"g{h}"]][f"x{h}"].dropna()
        out[f"not_fallen_regime_x{h}"] = f"{g.mean():.4f} t{g.mean()/(g.std()/np.sqrt(len(g))):.2f} n{len(g)}"
    # correlations
    for h in (1, 3, 5, 10):
        g = F[F[f"g{h}"]].dropna(subset=[f"x{h}"])
        for v in ("share", "ret10", "worst_z"):
            r, p = stats.spearmanr(g[v], g[f"x{h}"])
            out[f"spearman_{v}_x{h}"] = f"rho {r:.3f} n {len(g)}"
    g5 = F[F["g5"]].dropna(subset=["x5"])
    out["by_coin_x5"] = g5.groupby("coin")["x5"].agg(["mean", "count"])
    out["by_year_x5"] = g5.groupby("year")["x5"].agg(["mean", "count"])
    out["by_coin_spearman_share_x5"] = g5.groupby("coin").apply(lambda d: stats.spearmanr(d["share"], d["x5"])[0] if len(d) > 5 else np.nan)
    return out

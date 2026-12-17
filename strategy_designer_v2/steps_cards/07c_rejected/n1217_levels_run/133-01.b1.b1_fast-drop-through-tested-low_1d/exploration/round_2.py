def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    drift = {}
    rows = []
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; lo = df["low"].values; n = len(c)
            act = (df["regime"].values == "trending") & (df["forecast"].values < 0)
            ts = pd.to_datetime(df["timestamp"])
            day = ts.dt.floor("D").astype("int64").values
            yr = ts.dt.year.values
            for t in np.where(act)[0]:
                if t < 5:
                    continue
                r = {"coin": coin, "w": w, "t": t, "day": day[t], "year": yr[t],
                     "fc": df["forecast"].iloc[t], "drop5": c[t] / c[t-5] - 1,
                     "agit": df["regime_agitation"].iloc[t],
                     "low20": c[t] / lo[max(0, t-20):t].min() - 1}
                for h in H:
                    if t + h < n:
                        r[f"r{h}"] = c[t+h] / c[t] - 1
                        r[f"u{h}"] = r[f"r{h}"] - drift[(coin, h)]
                        r[f"cell{h}"] = t // h
                rows.append(r)
    D = pd.DataFrame(rows)

    def stat(sub, h):
        s = sub.dropna(subset=[f"u{h}"])
        s = s.sort_values("t").groupby(["coin", "w", f"cell{h}"]).head(1)
        if len(s) < 8:
            return pd.Series({"n": len(s)})
        m = s[f"u{h}"].mean()
        g = (s[f"u{h}"] - m).groupby(s["day"]).sum()
        G = len(g)
        se = np.sqrt(G / (G - 1) * (g ** 2).sum()) / len(s)
        return pd.Series({"n": len(s), "days": G, "unusual_long": m, "t_long": m / se,
                          "total": s[f"r{h}"].mean(), "share_up": (s[f"r{h}"] > 0).mean()})

    out = {}
    out["n_active_rows"] = len(D)
    out["by_h"] = pd.DataFrame({h: stat(D, h) for h in H}).T
    D["dq"] = pd.qcut(D.drop5, 4, labels=["q1_sharpest", "q2", "q3", "q4_mildest"])
    for h in [1, 5, 10, 20]:
        out[f"by_drop_h{h}"] = pd.DataFrame({k: stat(g, h) for k, g in D.groupby("dq")}).T
    out["drop_quart_edges"] = D.drop5.quantile([0.25, 0.5, 0.75])
    out["by_agit_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in D.groupby("agit")}).T
    out["by_agit_h10"] = pd.DataFrame({k: stat(g, 10) for k, g in D.groupby("agit")}).T
    out["by_coin_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in D.groupby("coin")}).T
    out["by_year_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in D.groupby("year")}).T
    out["by_window_h5"] = pd.DataFrame({k: stat(g, 5) for k, g in D.groupby("w")}).T
    # correlation drop5 vs forward return, per horizon, on grid
    cor = {}
    for h in [1, 5, 10, 20]:
        s = D.dropna(subset=[f"r{h}"]).sort_values("t").groupby(["coin", "w", f"cell{h}"]).head(1)
        rho, p = __import__("scipy").stats.spearmanr(s.drop5, s[f"r{h}"])
        cor[h] = {"n": len(s), "spearman_drop5_vs_fwd": rho, "p": p}
    out["rank_corr"] = pd.DataFrame(cor).T
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (1, 3, 5, 10)}
        for w, b in wins.items():
            c = b["close"].values
            for h in allr:
                idx = np.arange(0, len(c) - h, h)
                allr[h].extend(list(c[idx + h] / c[idx] - 1))
        drift[coin] = {h: np.mean(v) for h, v in allr.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r = c.pct_change()
            vol = r.rolling(20).std()
            rng = (b["high"] - b["low"]) / c
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "wid": rng / vol,
                "r1z": r / vol,
                "r5z": (c / c.shift(5) - 1) / (vol * np.sqrt(5)),
                "r20z": (c / c.shift(20) - 1) / (vol * np.sqrt(20)),
                "volrat": vol / r.rolling(90).std(),
                "gapz": (b["open"] / c.shift(1) - 1) / vol,
                "volz": np.log(b["volume"] / b["volume"].rolling(20).mean()),
                "dd60": c / c.rolling(60).max() - 1,
            })
            for h in (1, 3, 5, 10):
                f = c.shift(-h) / c - 1
                df[f"f{h}"] = -(f - drift[coin][h])  # short-direction excess
                df[f"g{h}"] = (df["pos"] % h == 0)
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    F = D[D["fa"]].copy()
    F["day"] = F["ts"].dt.floor("D")
    out = {"n_fa_bars": int(len(F)), "coins_fa": F.groupby("coin").size()}

    def tday(sub, col):
        s = sub.dropna(subset=[col]).groupby("day")[col].sum()
        n = len(s)
        if n < 5: return (np.nan, n)
        return (s.mean() / (s.std(ddof=1) / np.sqrt(n)), n)

    res = []
    for feat in ["clv", "wid", "r1z", "r5z", "r20z", "volrat", "gapz", "volz", "dd60"]:
        for h in (1, 3, 5, 10):
            sub = F[F[f"g{h}"]].dropna(subset=[feat, f"f{h}"]).copy()
            if len(sub) < 50: continue
            sub["q"] = pd.qcut(sub[feat].rank(method="first"), 5, labels=False)
            for q in range(5):
                s = sub[sub["q"] == q]
                t, n = tday(s, f"f{h}")
                res.append((feat, h, q, round(s[feat].mean(), 3), len(s), round(s[f"f{h}"].mean() * 100, 3), round(t, 2)))
    R = pd.DataFrame(res, columns=["feat", "h", "q", "featmean", "n", "short_excess_pct", "t_day"])
    for feat in R["feat"].unique():
        out["q_" + feat] = R[R["feat"] == feat].drop(columns="feat")
    # weekday, short excess 1d
    sub = F[F["g1"]].copy()
    sub["wd"] = sub["ts"].dt.weekday
    out["weekday_1d"] = sub.groupby("wd")["f1"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    # correlations (spearman) features vs f1..f10 on grid
    cr = []
    for feat in ["clv", "wid", "r1z", "r5z", "r20z", "volrat", "gapz", "volz", "dd60"]:
        for h in (1, 3, 5, 10):
            sub = F[F[f"g{h}"]].dropna(subset=[feat, f"f{h}"])
            rho, p = stats.spearmanr(sub[feat], sub[f"f{h}"])
            cr.append((feat, h, len(sub), round(rho, 3), round(p, 4)))
    out["spearman"] = pd.DataFrame(cr, columns=["feat", "h", "n", "rho", "p"])
    return out

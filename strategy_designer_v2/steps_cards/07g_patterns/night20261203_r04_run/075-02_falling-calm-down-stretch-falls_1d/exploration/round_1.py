def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (3, 5, 10)}
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float)
            for h in (3, 5, 10):
                idx = np.arange(0, len(c) - h, h)
                allr[h] += list(c.values[idx + h] / c.values[idx] - 1)
            r = c.pct_change()
            sd20 = r.rolling(20).std()
            sma20 = c.rolling(20).mean()
            f = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(c)),
                "trend": df["regime_trend"].values, "ag": df["regime_agitation"].values,
                "stretch": (c / sma20 - 1) / sd20,
                "ret5": c / c.shift(5) - 1,
                "ret20": c / c.shift(20) - 1,
                "ret60": c / c.shift(60) - 1,
                "volratio": sd20 / r.rolling(60).std(),
                "rangepos": (c - df["low"].rolling(20).min()) / (df["high"].rolling(20).max() - df["low"].rolling(20).min()),
                "dayclose": (c - df["low"]) / (df["high"] - df["low"]),
                "dayret": r,
                "vol_rel": df["volume"] / df["volume"].rolling(20).mean(),
                "wd": pd.to_datetime(df["timestamp"]).dt.weekday,
                "day": pd.to_datetime(df["timestamp"]).dt.floor("D"),
            })
            for h in (3, 5, 10):
                f[f"fwd{h}"] = c.shift(-h) / c - 1
            rows.append(f)
        for h in (3, 5, 10):
            drift[(coin, h)] = np.mean(allr[h])
    F = pd.concat(rows, ignore_index=True)
    F = F[(F.trend == "falling") & (F.ag == "calm")].copy()
    out = {}
    out["fc_bars"] = len(F)
    for h in (3, 5, 10):
        F[f"s{h}"] = -(F[f"fwd{h}"] - F.coin.map(lambda x: drift[(x, h)]))
    def tab(h, feat, q=5):
        G = F[(F.pos % h == 0)].dropna(subset=[feat, f"s{h}"]).copy()
        G["q"] = pd.qcut(G[feat], q, labels=False, duplicates="drop")
        res = []
        for k, g in G.groupby("q"):
            d = g.groupby("day")[f"s{h}"].sum()
            t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
            res.append({"q": k, "lo": g[feat].min(), "hi": g[feat].max(), "n": len(g),
                        "mean_short": g[f"s{h}"].mean(), "t_day": t})
        rho = stats.spearmanr(G[feat], G[f"s{h}"])
        df_ = pd.DataFrame(res)
        df_["rho_all"] = rho.correlation
        df_["p_all"] = rho.pvalue
        return df_
    for feat in ["stretch", "ret5", "ret20", "ret60", "volratio", "rangepos", "dayclose", "dayret", "vol_rel"]:
        for h in (5, 10):
            out[f"{feat}_h{h}"] = tab(h, feat)
    G = F[F.pos % 5 == 0]
    out["wd_h5"] = G.groupby("wd")["s5"].agg(["count", "mean"])
    out["coin_h10"] = F[F.pos % 10 == 0].groupby("coin")["s10"].agg(["count", "mean"])
    out["window_h10"] = F[F.pos % 10 == 0].groupby("w")["s10"].agg(["count", "mean"])
    return out

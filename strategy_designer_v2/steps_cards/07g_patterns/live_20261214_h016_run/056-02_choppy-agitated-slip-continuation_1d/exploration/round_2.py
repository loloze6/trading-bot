def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in (5, 10, 20):
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in ws.items():
            d = df.reset_index(drop=True).copy()
            c = d["close"]
            r1 = c.pct_change()
            f = pd.DataFrame({
                "coin": coin, "w": w, "wn": int(w[1:]), "pos": np.arange(len(d)),
                "day": pd.to_datetime(d["timestamp"]).dt.floor("D"),
                "ca": (d["regime_trend"] == "choppy") & (d["regime_agitation"] == "agitated"),
                "ret20": c / c.shift(20) - 1,
                "ret60": c / c.shift(60) - 1,
                "dlow20": c / d["low"].rolling(20).min() - 1,
                "dhigh20": c / d["high"].rolling(20).max() - 1,
                "alloc": d["postRebalance_current_allocation"],
                "fc": d["forecast"],
            })
            sd20 = r1.rolling(60).std() * np.sqrt(20)
            f["z20"] = f["ret20"] / sd20
            rng = (d["high"] - d["low"]) / c
            f["rngrel"] = rng / rng.rolling(20).mean()
            for h in (5, 10, 20):
                f[f"fw{h}"] = (c.shift(-h) / c - 1) - drift[(coin, h)]
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in (5, 10, 20):
        G = F[F["ca"] & (F["pos"] % h == 0)].dropna(subset=[f"fw{h}"])
        for ft in ["ret20", "z20", "ret60", "dlow20", "dhigh20", "rngrel"]:
            g = G.dropna(subset=[ft]).copy()
            if len(g) < 20:
                continue
            rho, p = stats.spearmanr(g[ft], g[f"fw{h}"])
            early = g[g["wn"] <= 12]; late = g[g["wn"] > 12]
            re = stats.spearmanr(early[ft], early[f"fw{h}"])[0] if len(early) > 8 else np.nan
            rl = stats.spearmanr(late[ft], late[f"fw{h}"])[0] if len(late) > 8 else np.nan
            neg = g[g[ft] < 0] if ft in ("ret20", "z20", "ret60") else g[g[ft] < g[ft].median()]
            dd = neg.groupby("day")[f"fw{h}"].sum()
            tneg = dd.mean() / (dd.std() / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
            res.append((ft, h, len(g), rho, p, re, rl, len(neg), neg[f"fw{h}"].mean(), tneg, len(dd)))
    out["ca spearman and low-half"] = pd.DataFrame(res, columns=["feat", "h", "n", "rho", "p", "rho_w<=12", "rho_w>12", "n_low", "mean_low", "t_low_day", "days_low"]).round(4)
    # book: ca coin-days, return of position held by sign of ret20
    F["nd"] = F.groupby(["coin", "w"])["fw5"].shift(0)
    Fca = F[F["ca"]].copy()
    Fca["r_next"] = F.loc[Fca.index, "fw5"]
    out["ca share of coin-days by ret20 sign"] = Fca.groupby(np.sign(Fca["ret20"]))["fw20"].agg(["count", "mean"]).round(4)
    out["ca by coin grid20 fw20"] = F[F["ca"] & (F["pos"] % 20 == 0)].groupby("coin")["fw20"].agg(["count", "mean"]).round(4)
    return out

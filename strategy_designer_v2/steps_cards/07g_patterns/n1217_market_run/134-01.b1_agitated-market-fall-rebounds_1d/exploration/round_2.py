def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "mret": b["market_return"].astype(float),
                "r0": c / c.shift(1) - 1,
                "r1": c.shift(-1) / c - 1,
                "r2": c.shift(-2) / c - 1,
                "r3": c.shift(-3) / c - 1,
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
            })
            d["mabs30"] = d["mret"].abs().shift(1).rolling(30, min_periods=20).mean()
            d["mz"] = d["mret"] / d["mabs30"]
            d["idio"] = d["r0"] - d["mret"]
            d["pos"] = np.arange(len(d))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D")
    for h in [1, 2, 3]:
        D[f"x{h}"] = D[f"r{h}"] - D[f"r{h}"].mean()
    out = {}

    def summ(g, col="x1"):
        g = g.dropna(subset=[col])
        bd = g.groupby("day")[col].sum()
        t = bd.mean() / (bd.std() / np.sqrt(len(bd))) if len(bd) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(bd), "mean_bps": g[col].mean() * 1e4, "t_day": t})

    D["tg"] = np.where(D["trend"] == "rising", "rising", np.where(D["trend"] == "unknown", "unk", "nonrising"))
    D["mzq"] = pd.cut(D["mz"], [-np.inf, -2, -1, -0.5, 0, np.inf])
    out["trend_x_mz"] = D.groupby(["tg", "mzq"], observed=True).apply(summ)
    D["ag"] = D["agit"]
    out["trend_agit_x_mz_deep"] = D[D["mz"] < -1].groupby(["tg", "ag"]).apply(summ)
    # graded weighted mean, non-rising, forecast = clip(-mz,0)
    NR = D[(D["tg"] == "nonrising") & (D["mz"] < 0)].dropna(subset=["x1"]).copy()
    NR["f"] = -NR["mz"]
    NR["wx"] = NR["f"] * NR["x1"]
    bd = NR.groupby("day")[["wx", "f"]].sum()
    wm = bd["wx"].sum() / bd["f"].sum()
    dev = (NR["f"] * (NR["x1"] - wm)).groupby(NR["day"]).sum()
    se = np.sqrt((dev ** 2).sum()) / bd["f"].sum()
    out["nonrising_weighted"] = pd.Series({"wmean_bps": wm * 1e4, "t": wm / se, "cases": len(NR), "days": len(bd)})
    # windows, non-rising deep falls
    out["nonrising_deep_by_window"] = D[(D["tg"] == "nonrising") & (D["mz"] < -1)].groupby("win").apply(summ)
    out["nonrising_deep_by_year"] = D[(D["tg"] == "nonrising") & (D["mz"] < -1)].groupby(D["ts"].dt.year).apply(summ)
    # horizons
    hh = {}
    for h in [1, 2, 3]:
        g = D[(D["tg"] == "nonrising") & (D["mz"] < -1) & (D["pos"] % h == 0)]
        hh[f"h{h}"] = summ(g, f"x{h}")
    out["nonrising_deep_horizons"] = pd.DataFrame(hh).T
    # coin's own vs market, non-rising deep
    g = D[(D["tg"] == "nonrising") & (D["mz"] < -1)].copy()
    g["iq"] = pd.qcut(g["idio"], 3, labels=["fell_more", "mid", "fell_less"])
    out["nonrising_deep_by_idio"] = g.groupby("iq", observed=True).apply(summ)
    # non-rising, coin own fall but market not down
    out["nonrising_coin_down_mkt_up"] = summ(D[(D["tg"] == "nonrising") & (D["r0"] < -0.03) & (D["mz"] > 0)])
    out["by_coin_nonrising_deep"] = D[(D["tg"] == "nonrising") & (D["mz"] < -1)].groupby("coin").apply(summ)
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    sd = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            sd[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            f = b["forecast"].fillna(0).values
            c = b["close"].values
            raw = b.get("debug_info.components.tested_low.last_history_value")
            raw = raw.values if raw is not None else np.full(len(b), np.nan)
            prev = np.r_[0, f[:-1]]
            sig = (f < 0) & ((prev >= 0) | (f - prev <= -2))
            seen = set()
            for i in np.where(sig)[0]:
                cell = i // 5
                if cell in seen:
                    continue
                seen.add(cell)
                r = {"coin": coin, "window": w, "trend": b["regime_trend"].iloc[i],
                     "agit": b["regime_agitation"].iloc[i], "raw": raw[i], "f": f[i],
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                for h in H:
                    if i + h < len(c):
                        tot = -(c[i + h] / c[i] - 1)
                        r[f"tot{h}"] = tot
                        r[f"unu{h}"] = tot + drift[(coin, h)]
                    else:
                        r[f"tot{h}"] = np.nan; r[f"unu{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)

    def summ(g, col="unu5"):
        x = g[col].dropna()
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean%": np.nan, "t": np.nan})
        dd = g.dropna(subset=[col]).groupby("day")[col].sum()
        dd = dd - x.mean() * g.dropna(subset=[col]).groupby("day").size()
        se = np.sqrt((dd ** 2).sum()) / len(x)
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / se if se > 0 else np.nan})

    out = {}
    out["by_horizon"] = pd.DataFrame({h: summ(d, f"unu{h}") for h in H}).T
    out["by_horizon_total"] = pd.DataFrame({h: summ(d, f"tot{h}") for h in H}).T
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_trend"] = d.groupby("trend").apply(summ)
    out["by_agit"] = d.groupby("agit").apply(summ)
    out["by_trend_agit"] = d.groupby(["trend", "agit"]).apply(summ)
    out["by_year"] = d.groupby("year").apply(summ)
    d["rawq"] = pd.qcut(d["raw"].rank(method="first"), 4, labels=False)
    out["by_raw_quartile"] = d.groupby("rawq").apply(summ)
    out["by_raw_quartile_h10"] = d.groupby("rawq").apply(lambda g: summ(g, "unu10"))
    d["fq"] = pd.qcut(d["f"].rank(method="first"), 4, labels=False)
    out["by_forecast_quartile"] = d.groupby("fq").apply(summ)
    out["trend_h10"] = d.groupby("trend").apply(lambda g: summ(g, "unu10"))
    out["trend_h20"] = d.groupby("trend").apply(lambda g: summ(g, "unu20"))
    out["ncases"] = len(d)
    return out

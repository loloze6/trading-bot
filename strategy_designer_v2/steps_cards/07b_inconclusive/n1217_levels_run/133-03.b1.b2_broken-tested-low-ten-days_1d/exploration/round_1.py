def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    bars = data["bars"]
    tcol = "debug_info.components.touches.last_history_value"
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        g = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            g += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(g) if g else np.nan
        usual[coin] = np.std(g, ddof=1) if len(g) > 1 else np.nan
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            f = b["forecast"].fillna(0).values
            df = np.r_[0, np.diff(f)]
            sig = (df <= -2) & (f < 0)
            n = len(c)
            cell = np.arange(n) // H
            seen = set()
            for i in np.where(sig)[0]:
                if cell[i] in seen:
                    continue
                seen.add(cell[i])
                rec = {"coin": coin, "win": w, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                       "touch": b[tcol].iloc[i] if tcol in b else np.nan,
                       "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                       "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                # breakdown depth: close vs 20-day low before
                lo20 = b["low"].iloc[max(0, i-20):i].min() if i > 0 else np.nan
                rec["below20low"] = c[i] / lo20 - 1 if lo20 == lo20 else np.nan
                r30 = c[i] / c[i-30] - 1 if i >= 30 else np.nan
                rec["ret30"] = r30
                for h in (3, 5, 10, 20):
                    if i + h < n:
                        r = c[i+h] / c[i] - 1
                        rec[f"ex{h}"] = -(r - drift[coin] * h / H)
                        rec[f"raw{h}"] = -r
                rows.append(rec)
    d = pd.DataFrame(rows)
    def summ(x, col="ex10"):
        x = x.dropna(subset=[col])
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean": x[col].mean() if len(x) else np.nan, "t": np.nan, "days": x["day"].nunique()})
        s = x.groupby("day")[col].sum()
        m = x[col].mean()
        dev = x.assign(dv=x[col]-m).groupby("day")["dv"].sum()
        G = len(dev)
        se = np.sqrt((dev**2).sum() * G/(G-1)) / len(x)
        return pd.Series({"n": len(x), "mean": m, "t": m/se, "days": G})
    out = {}
    out["all_by_horizon"] = pd.DataFrame({h: summ(d, f"ex{h}") for h in (3, 5, 10, 20)}).T
    out["raw_by_horizon"] = pd.DataFrame({h: summ(d, f"raw{h}") for h in (3, 5, 10, 20)}).T
    out["by_touch"] = d.groupby(d["touch"].clip(upper=6)).apply(summ)
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_year"] = d.groupby("year").apply(summ)
    out["by_trend"] = d.groupby("trend").apply(summ)
    out["by_agit"] = d.groupby("agit").apply(summ)
    out["by_regime"] = d.groupby(["trend", "agit"]).apply(summ)
    d["depthq"] = pd.qcut(d["below20low"], 4, labels=False, duplicates="drop")
    out["by_depth_below20low"] = d.groupby("depthq").apply(summ)
    out["depth_q_edges"] = d.groupby("depthq")["below20low"].agg(["min", "max"])
    d["r30q"] = pd.qcut(d["ret30"], 4, labels=False, duplicates="drop")
    out["by_ret30"] = d.groupby("r30q").apply(summ)
    out["r30_edges"] = d.groupby("r30q")["ret30"].agg(["min", "max"])
    out["touch_counts"] = d["touch"].describe()
    return out

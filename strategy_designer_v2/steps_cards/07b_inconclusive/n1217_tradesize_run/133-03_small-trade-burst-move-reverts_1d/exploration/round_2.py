def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    comp = "debug_info.components.crowd_burst_reversal.last_history_value"
    out = {}
    H = (1, 2, 3, 5)
    def coin_stats(wd, h):
        rs = []
        for w, b in wd.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - h, h)
            rs.extend(c[idx + h] / c[idx] - 1)
        rs = np.array(rs)
        return np.nanmean(rs), np.nanstd(rs)
    rows = []
    for coin, wd in bars.items():
        st = {h: coin_stats(wd, h) for h in H}
        for w, b in wd.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            raw = pd.to_numeric(b[comp], errors="coerce").fillna(0).values if comp in b else np.zeros(n)
            f = b["forecast"].fillna(0).values
            dr = np.r_[np.nan, c[1:] / c[:-1] - 1]
            ts = pd.to_datetime(b["timestamp"])
            # situation: raw component nonzero, first in 2-bar grid cell
            for cell in range(0, n, 2):
                for t in (cell, cell + 1):
                    if t >= n or t == 0 or raw[t] == 0 or np.isnan(dr[t]):
                        continue
                    sgn = -np.sign(dr[t])  # against the day's move
                    r = {"coin": coin, "window": w, "day": ts[t].normalize(), "year": ts[t].year,
                         "side": "long_after_down" if sgn > 0 else "short_after_up",
                         "raw": abs(raw[t]), "absf": abs(f[t]), "absmove": abs(dr[t]) / st[1][1],
                         "trend": b["regime_trend"].iloc[t]}
                    for h in H:
                        r[f"x{h}"] = sgn * (c[t + h] / c[t] - 1 - st[h][0]) if t + h < n else np.nan
                    rows.append(r)
                    break
    d = pd.DataFrame(rows)
    def tstat(g, col="x2"):
        g = g.dropna(subset=[col])
        if len(g) < 5:
            return pd.Series({"n": len(g), "mean%": np.nan, "t": np.nan, "days": 0})
        m = g[col].mean()
        dev = (g[col] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "mean%": 100 * m, "t": m / se, "days": g["day"].nunique()})
    out["all_h"] = pd.DataFrame({f"h{h}": tstat(d, f"x{h}") for h in H}).T
    for s, g in d.groupby("side"):
        out[f"{s}_h"] = pd.DataFrame({f"h{h}": tstat(g, f"x{h}") for h in H}).T
        g = g.copy()
        g["rq"] = pd.qcut(g["raw"].rank(method="first"), 3, labels=False)
        out[f"{s}_by_raw_tercile_h2"] = g.groupby("rq").apply(tstat)
        g["mq"] = pd.qcut(g["absmove"].rank(method="first"), 3, labels=False)
        out[f"{s}_by_move_tercile_h2"] = g.groupby("mq").apply(tstat)
        out[f"{s}_by_year_h2"] = g.groupby("year").apply(tstat)
        out[f"{s}_by_trend_h2"] = g.groupby("trend").apply(tstat)
        out[f"{s}_corr_raw_x2"] = float(g[["raw", "x2"]].dropna().corr().iloc[0, 1])
    return out

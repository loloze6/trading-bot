def explore(data):
    import numpy as np, pandas as pd
    H = [1, 2, 3, 6]
    rows = []
    coin_mean = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(c[idx + h] / c[idx] - 1)
            coin_mean[(coin, h)] = np.mean(rs) if rs else 0.0
        sd6 = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 6, 6)
            sd6.extend(c[idx + 6] / c[idx] - 1)
        usual6 = np.std(sd6)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lo, hi, cl, vo = b["low"], b["high"], b["close"], b["volume"]
            pl = lo.shift(1).rolling(6).min()
            ph = hi.shift(1).rolling(6).max()
            vr = vo / vo.shift(1).rolling(30).mean()
            rng = (hi - lo).replace(0, np.nan)
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            ev = {
                "low_reclaim": (lo < pl) & (cl >= pl),
                "high_reclaim": (hi > ph) & (cl <= ph),
                "high_break": (hi > ph) & (cl > ph),
            }
            for kind, m in ev.items():
                m = m.fillna(False).values
                for h in H:
                    cell = np.arange(n) // h
                    seen = set()
                    for t in np.where(m)[0]:
                        if cell[t] in seen or t + h >= n:
                            continue
                        seen.add(cell[t])
                        r = cl[t + h] / cl[t] - 1
                        if kind.startswith("low"):
                            depth = (pl[t] - lo[t]) / pl[t]
                            back = (cl[t] - pl[t]) / pl[t]
                        elif kind == "high_reclaim":
                            depth = (hi[t] - ph[t]) / ph[t]
                            back = (ph[t] - cl[t]) / ph[t]
                        else:
                            depth = (hi[t] - ph[t]) / ph[t]
                            back = (cl[t] - ph[t]) / ph[t]
                        rows.append((coin, w, kind, h, r, r - coin_mean[(coin, h)], vr[t], depth, back,
                                     b["regime_trend"][t], b["regime_agitation"][t], ts[t].year, ts[t].date(), usual6))
    df = pd.DataFrame(rows, columns=["coin", "w", "kind", "h", "r", "ex", "vr", "depth", "back", "trend", "agit", "year", "day", "u6"])

    def tday(g):
        s = g.groupby("day")["ex"].sum()
        nd = len(s)
        m = g["ex"].mean()
        se = s.std(ddof=1) * np.sqrt(nd) / len(g) if nd > 1 else np.nan
        return pd.Series({"n": len(g), "days": nd, "mean_ex_%": 100 * m, "t": m / se if se else np.nan})

    def slope_t(g, x):
        g = g.dropna(subset=[x, "ex"])
        xr = g[x].rank(pct=True) - 0.5
        X = np.column_stack([np.ones(len(g)), xr.values])
        y = g["ex"].values
        XtX = np.linalg.inv(X.T @ X)
        bb = XtX @ X.T @ y
        e = y - X @ bb
        sc = pd.DataFrame(X * e[:, None]).groupby(g["day"].values).sum().values
        V = XtX @ (sc.T @ sc) @ XtX
        return pd.Series({"n": len(g), "slope_rank_%": 100 * bb[1], "t": bb[1] / np.sqrt(V[1, 1])})

    out = {}
    rows2 = []
    for (k, h), g in df.groupby(["kind", "h"]):
        for x in ["vr", "depth", "back"]:
            s = slope_t(g, x)
            rows2.append((k, h, x, s["n"], s["slope_rank_%"], s["t"]))
    out["rank_slopes"] = pd.DataFrame(rows2, columns=["kind", "h", "x", "n", "slope_%", "t"]).set_index(["kind", "h", "x"])
    hr = df[(df.kind == "high_reclaim") & (df.h == 6)]
    out["hr6_by_trend_agit"] = hr.groupby(["trend", "agit"]).apply(tday)
    hrc = hr[hr.agit == "calm"].copy()
    hrc["vr_q"] = pd.qcut(hrc["vr"].rank(method="first"), 3, labels=False)
    hrc["d_q"] = pd.qcut(hrc["depth"].rank(method="first"), 3, labels=False)
    out["hr6_calm_by_vr"] = hrc.groupby("vr_q").apply(tday)
    out["hr6_calm_by_depth"] = hrc.groupby("d_q").apply(tday)
    out["hr6_by_window"] = hr.groupby("w").apply(tday)[["n", "mean_ex_%", "t"]]
    hb = df[(df.kind == "high_break") & (df.h == 3)]
    out["hb3_by_window"] = hb.groupby("w").apply(tday)[["n", "mean_ex_%", "t"]]
    out["hb3_by_trend_agit"] = hb.groupby(["trend", "agit"]).apply(tday)
    lr = df[(df.kind == "low_reclaim") & (df.h == 1)]
    out["lr1_by_window"] = lr.groupby("w").apply(tday)[["n", "mean_ex_%", "t"]]
    out["lr1_by_trend"] = lr.groupby("trend").apply(tday)
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 6, 12]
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
                "low_break": (lo < pl) & (cl < pl),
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
                            loc = (cl[t] - lo[t]) / rng[t]
                        else:
                            depth = (hi[t] - ph[t]) / ph[t]
                            loc = (hi[t] - cl[t]) / rng[t]
                        rows.append((coin, w, kind, h, r, r - coin_mean[(coin, h)], vr[t], depth, loc,
                                     b["regime_trend"][t], b["regime_agitation"][t], ts[t].year, ts[t].date()))
    df = pd.DataFrame(rows, columns=["coin", "w", "kind", "h", "r", "ex", "vr", "depth", "loc", "trend", "agit", "year", "day"])

    def tday(g):
        s = g.groupby("day")["ex"].sum()
        nd = len(s)
        m = g["ex"].mean()
        se = s.std(ddof=1) * np.sqrt(nd) / len(g) if nd > 1 else np.nan
        return pd.Series({"n": len(g), "days": nd, "mean_ex_%": 100 * m, "t": m / se if se else np.nan,
                          "mean_raw_%": 100 * g["r"].mean()})

    out = {}
    out["by_kind_h"] = df.groupby(["kind", "h"]).apply(tday)
    d3 = df[df.h == 3].copy()
    for col in ["vr", "depth", "loc"]:
        d3[col + "_q"] = d3.groupby("kind")[col].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=False))
    out["h3_kind_by_depth_tercile"] = d3.groupby(["kind", "depth_q"]).apply(tday)[["n", "mean_ex_%", "t"]]
    out["h3_kind_by_loc_tercile"] = d3.groupby(["kind", "loc_q"]).apply(tday)[["n", "mean_ex_%", "t"]]
    out["h3_kind_by_vr_tercile"] = d3.groupby(["kind", "vr_q"]).apply(tday)[["n", "mean_ex_%", "t"]]
    d6 = df[(df.h == 6) & df.kind.isin(["low_reclaim", "high_reclaim"])]
    out["h6_reclaim_by_trend"] = d6.groupby(["kind", "trend"]).apply(tday)[["n", "mean_ex_%", "t"]]
    out["h6_reclaim_by_agit"] = d6.groupby(["kind", "agit"]).apply(tday)[["n", "mean_ex_%", "t"]]
    out["h3_reclaim_by_coin"] = d3[d3.kind.isin(["low_reclaim", "high_reclaim"])].groupby(["kind", "coin"]).apply(tday)[["n", "mean_ex_%", "t"]]
    return out

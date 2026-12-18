def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in range(1, 12) if f"other_close_{k}" in b.columns]
            d1 = []
            for k in oc:
                x = b[f"other_close_{k}"].astype(float)
                d1.append(np.sign(x / x.shift(1) - 1))
            own = np.sign(c / c.shift(1) - 1)
            M = pd.concat(d1 + [own], axis=1)
            netday = M.sum(axis=1, min_count=1) / M.notna().sum(axis=1)
            df = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(len(b)), "ts": b["timestamp"],
                               "r3": c.pct_change(3), "r5": c.pct_change(5),
                               "br3": netday.rolling(3).mean(), "br5": netday.rolling(5).mean(),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "year": pd.to_datetime(b["timestamp"]).dt.year})
            for h in (10, 15, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    for h in (10, 15, 20):
        A[f"u{h}"] = A[f"f{h}"] - A[f"f{h}"].where(A["i"] % h == 0).groupby(A["coin"]).transform("mean")
    def ct(s, days):
        s = s.dropna(); dd = days.loc[s.index]
        n = len(s); m = s.mean()
        g = (s - m).groupby(dd).sum(); D = len(g)
        se = np.sqrt(D / (D - 1) * (g ** 2).sum()) / n if D > 1 else np.nan
        return round(m, 4), round(m / se, 2) if se else np.nan, n, D
    out = {}
    # broad fall (r3<0, br3>=? broad down means breadth strongly negative)
    A["broad_down3"] = (A.r3 < 0) & (A.br3 < 0)
    A["broad_up3"] = (A.r3 > 0) & (A.br3 > 0)
    res = []
    for h in (10, 15, 20):
        for scope, sub in [("all", A), ("rising", A[A.trend == "rising"]), ("falling", A[A.trend == "falling"]), ("choppy", A[A.trend == "choppy"])]:
            for nm in ("broad_down3", "broad_up3"):
                g = sub[(sub.i % h == 0) & sub[nm]]
                m, t, n, D = ct(g[f"u{h}"], g["ts"])
                res.append({"h": h, "scope": scope, "sit": nm, "u": m, "t": t, "n": n, "days": D})
    out["broad_moves_by_trend"] = pd.DataFrame(res)
    # graded: in all, h=10 and 20, broad-down strength = -br3 terciles among r3<0
    for h in (10, 20):
        g = A[(A.i % h == 0) & (A.r3 < 0)].dropna(subset=[f"u{h}", "br3"]).copy()
        g["q"] = pd.qcut(g["br3"], 4, labels=False, duplicates="drop")
        res = []
        for q, gg in g.groupby("q"):
            m, t, n, D = ct(gg[f"u{h}"], gg["ts"])
            res.append({"br3_q(0=most down)": q, "br3": round(gg.br3.mean(), 2), "u": m, "t": t, "n": n})
        out[f"down3_by_breadth_h{h}"] = pd.DataFrame(res)
        g = A[(A.i % h == 0) & (A.r3 > 0)].dropna(subset=[f"u{h}", "br3"]).copy()
        g["q"] = pd.qcut(g["br3"], 4, labels=False, duplicates="drop")
        res = []
        for q, gg in g.groupby("q"):
            m, t, n, D = ct(gg[f"u{h}"], gg["ts"])
            res.append({"br3_q(3=most up)": q, "br3": round(gg.br3.mean(), 2), "u": m, "t": t, "n": n})
        out[f"up3_by_breadth_h{h}"] = pd.DataFrame(res)
    # broad down 20d by coin and by year
    g = A[(A.i % 20 == 0) & A.broad_down3].dropna(subset=["u20"])
    out["broad_down_u20_by_coin"] = g.groupby("coin")["u20"].agg(["mean", "count"]).round(4)
    out["broad_down_u20_by_year"] = g.groupby("year")["u20"].agg(["mean", "count"]).round(4)
    g = A[(A.i % 10 == 0) & A.broad_down3].dropna(subset=["u10"])
    out["broad_down_u10_by_year"] = g.groupby("year")["u10"].agg(["mean", "count"]).round(4)
    # 5-day version, h=10
    res = []
    for scope, sub in [("all", A), ("rising", A[A.trend == "rising"])]:
        g = sub[(sub.i % 10 == 0)].dropna(subset=["u10", "br5", "r5"])
        for nm, msk in [("up_lone5", (g.r5 > 0) & (g.br5 <= 0)), ("up_broad5", (g.r5 > 0) & (g.br5 > 0)),
                        ("down_lone5", (g.r5 < 0) & (g.br5 >= 0)), ("down_broad5", (g.r5 < 0) & (g.br5 < 0))]:
            gg = g[msk]; m, t, n, D = ct(gg["u10"], gg["ts"])
            res.append({"scope": scope, "sit": nm, "u10": m, "t": t, "n": n, "days": D})
    out["five_day_situations_h10"] = pd.DataFrame(res)
    return out

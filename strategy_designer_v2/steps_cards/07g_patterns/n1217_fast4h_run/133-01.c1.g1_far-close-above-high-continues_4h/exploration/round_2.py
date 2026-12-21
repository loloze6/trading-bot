def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 60: continue
            h, l, c, v = b.high, b.low, b.close, b.volume
            H6 = h.shift(1).rolling(6).max(); L6 = l.shift(1).rolling(6).min()
            rng = (h - l).shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b.timestamp).dt.floor("D"),
                "year": pd.to_datetime(b.timestamp).dt.year,
                "agit": b.regime_agitation, "trend": b.regime_trend,
                "up_pierce": (h - H6) / rng, "up_close": (c - H6) / rng,
                "dn_pierce": (L6 - l) / rng, "dn_close": (L6 - c) / rng,
                "back": (h - c) / rng,
                "vr": vr,
                "f3": c.shift(-3) / c - 1, "f6": c.shift(-6) / c - 1,
            })
            d["grid3"] = (np.arange(len(b)) % 3 == 0)
            d["grid6"] = (np.arange(len(b)) % 6 == 0)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    dr3 = D[D.grid3].groupby("coin").f3.mean(); dr6 = D[D.grid6].groupby("coin").f6.mean()
    D["u3"] = D.f3 - D.coin.map(dr3); D["u6"] = D.f6 - D.coin.map(dr6)

    def stat(sub, col, sign, grid):
        s = sub[sub[grid]].dropna(subset=[col])
        if len(s) < 15: return pd.Series({"n": len(s), "mean%": np.nan, "t": np.nan, "days": 0})
        x = sign * s[col]; m = x.mean()
        se = np.sqrt(((x - m).groupby(s.day).sum() ** 2).sum()) / len(x)
        return pd.Series({"n": len(s), "mean%": 100 * m, "t": m / se if se > 0 else np.nan, "days": s.day.nunique()})

    sw_up = (D.up_pierce > 0) & (D.up_close < 0)
    sw_dn = (D.dn_pierce > 0) & (D.dn_close < 0)
    out = {}
    # baseline by agitation (all bars), and sweeps by agitation, both horizons
    res = {}
    for ag in ["calm", "agitated", "unknown"]:
        A = D[D.agit == ag]
        for col, grid in [("u3", "grid3"), ("u6", "grid6")]:
            res[(ag, "all bars long", col)] = stat(A, col, 1, grid)
            res[(ag, "sweep high short", col)] = stat(A[sw_up[A.index]], col, -1, grid)
            res[(ag, "sweep low long", col)] = stat(A[sw_dn[A.index]], col, 1, grid)
    out["by_agitation"] = pd.DataFrame(res).T

    # calm sweep high short: grading by pierce depth, closing-back distance, volume; by year; by coin
    C = D[(D.agit == "calm") & sw_up].copy()
    res = {}
    for col in ["up_pierce", "back", "vr"]:
        C["q"] = pd.qcut(C[col], 3, labels=["lo", "mid", "hi"])
        for q, g in C.groupby("q", observed=True):
            res[(col, q, "u3")] = stat(g, "u3", -1, "grid3")
            res[(col, q, "u6")] = stat(g, "u6", -1, "grid6")
    out["calm_sweep_high_grades"] = pd.DataFrame(res).T
    out["calm_sweep_high_by_year_u6"] = pd.DataFrame({y: stat(g, "u6", -1, "grid6") for y, g in C.groupby("year")}).T
    out["calm_sweep_high_by_coin_u6"] = pd.DataFrame({k: stat(g, "u6", -1, "grid6") for k, g in C.groupby("coin")}).T
    # calm all bars: short baseline by year for comparison
    CA = D[D.agit == "calm"]
    out["calm_allbars_short_by_year_u6"] = pd.DataFrame({y: stat(g, "u6", -1, "grid6") for y, g in CA.groupby("year")}).T
    return out

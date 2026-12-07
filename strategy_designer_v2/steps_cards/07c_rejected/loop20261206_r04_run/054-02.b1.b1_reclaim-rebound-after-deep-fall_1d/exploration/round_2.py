def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    frames = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            c = b["close"]
            low30 = b["low"].shift(1).rolling(30, min_periods=30).min()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            f = pd.DataFrame({
                "coin": coin, "w": w, "i": np.arange(n),
                "ts": pd.to_datetime(b["timestamp"]),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "ev": (b["low"] < low30) & (b["close"] >= low30),
                "dist_low30": c / low30 - 1,
                "pierce": (low30 - b["low"]) / low30,
                "clpos": (c - b["low"]) / rng,
                "lwick": (np.minimum(b["open"], c) - b["low"]) / rng,
                "r60": c / c.shift(60) - 1,
                "r5p": c / c.shift(5) - 1,
                "r20p": c / c.shift(20) - 1,
                "r1p": c / c.shift(1) - 1,
            })
            for h in (1, 3, 5, 10):
                f[f"f{h}"] = c.shift(-h) / c - 1
            frames.append(f)
    df = pd.concat(frames, ignore_index=True)
    df["day"] = df["ts"].dt.floor("D")
    df["year"] = df["ts"].dt.year
    df["reg"] = df["trend"].astype(str) + "_" + df["agit"].astype(str)
    for h in (1, 3, 5, 10):
        d = df[df["i"] % h == 0].groupby("coin")[f"f{h}"].mean()
        df[f"u{h}"] = df[f"f{h}"] - df["coin"].map(d)

    def tcl(s, col):
        s = s.dropna(subset=[col])
        N = len(s)
        if N < 3:
            return N, np.nan, np.nan, 0
        m = s[col].mean()
        dev = (s[col] - m).groupby(s["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / N if G > 1 else np.nan
        return N, m, m / se if se and se > 0 else np.nan, G

    out = {}
    # events by regime, 5-day grid, first per cell
    df["cell5"] = df["i"] // 5
    ev = df[df.ev].sort_values("i").groupby(["coin", "w", "cell5"]).head(1)
    rows = []
    for r, g in ev.groupby("reg"):
        for h in (1, 5, 10):
            N, m, t, G = tcl(g, f"u{h}")
            rows.append(dict(reg=r, h=h, n=N, days=G, mean_u=m, t=t))
    out["events_by_regime"] = pd.DataFrame(rows)

    # FA grid cases (5-day grid): graded relations
    fa = df[(df.trend == "falling") & (df.agit == "agitated") & (df["i"] % 5 == 0)].dropna(subset=["u5"])
    out["FA_grid_n_days"] = f"{len(fa)} cases, {fa['day'].nunique()} days, coins {fa['coin'].nunique()}"
    sp = {}
    for col in ("dist_low30", "clpos", "lwick", "r60", "r20p", "r5p", "r1p"):
        s = fa.dropna(subset=[col])
        rho, p = stats.spearmanr(s[col], s["u5"])
        sp[col] = dict(n=len(s), rho=rho, p=p)
        q = pd.qcut(s[col].rank(method="first"), 3, labels=["lo", "mid", "hi"])
        tab = []
        for k, g in s.groupby(q, observed=True):
            N, m, t, G = tcl(g, "u5")
            tab.append(dict(tercile=k, n=N, days=G, mean_x=g[col].mean(), mean_u5=m, t=t))
        out[f"FA_u5_by_{col}"] = pd.DataFrame(tab)
    out["FA_spearman_u5"] = pd.DataFrame(sp).T
    # FA by coin and year
    out["FA_by_coin"] = fa.groupby("coin")["u5"].agg(["count", "mean"])
    out["FA_by_year"] = fa.groupby("year")["u5"].agg(["count", "mean"])
    # FA 1-day grid: close position near low vs u1 graded
    fa1 = df[(df.trend == "falling") & (df.agit == "agitated")].dropna(subset=["u3"])
    fa1 = fa1[fa1["i"] % 3 == 0]
    rows = []
    for col in ("dist_low30", "r20p", "lwick", "clpos"):
        s = fa1.dropna(subset=[col])
        rho, p = stats.spearmanr(s[col], s["u3"])
        rows.append(dict(col=col, n=len(s), rho=rho, p=p))
    out["FA_spearman_u3_grid3"] = pd.DataFrame(rows)
    return out

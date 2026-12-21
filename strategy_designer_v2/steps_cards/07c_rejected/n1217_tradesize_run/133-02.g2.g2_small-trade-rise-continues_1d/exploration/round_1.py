def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 10, 20]
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            v = df["volume"].astype(float)
            n = df["trade_count"].astype(float).replace(0, np.nan)
            r3 = c / c.shift(3) - 1
            ats3 = v.rolling(3).sum() / n.rolling(3).sum()
            ats30 = v.rolling(30).sum() / n.rolling(30).sum()
            atsr = ats3 / ats30 - 1
            tc3 = n.rolling(3).sum() / (n.rolling(30).sum() / 10) - 1
            vol3 = v.rolling(3).sum() / (v.rolling(30).sum() / 10) - 1
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(df)), "r3": r3, "atsr": atsr,
                              "tc3": tc3, "vol3": vol3, "trend": df["regime_trend"], "agit": df["regime_agitation"],
                              "year": pd.to_datetime(df["timestamp"]).dt.year,
                              "day": pd.to_datetime(df["timestamp"]).dt.floor("D")})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per horizon on grid
    for h in H:
        g = A[A["pos"] % h == 0]
        dr = g.groupby("coin")[f"f{h}"].mean()
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(dr)
    def tstat(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 5: return (len(s), np.nan, np.nan)
        dd = s.groupby("day")[col].sum()
        m = s[col].mean()
        D = len(dd)
        se = np.sqrt((dd - dd.mean() * 0 - m * s.groupby("day")[col].size()).pow(2).sum()) / len(s) * np.sqrt(D / (D - 1))
        return (len(s), D, m, m / se)
    # 4 quadrants, all horizons, continuation measured in direction of 3d move
    res = []
    for h in H:
        g = A[(A["pos"] % h == 0)].dropna(subset=["r3", "atsr", f"x{h}"])
        for name, m in {"rise_small": (g.r3 > 0) & (g.atsr < 0), "rise_large": (g.r3 > 0) & (g.atsr > 0),
                        "fall_small": (g.r3 < 0) & (g.atsr < 0), "fall_large": (g.r3 < 0) & (g.atsr > 0)}.items():
            n_, D, mm, t = tstat(g[m], f"x{h}")
            res.append({"h": h, "group": name, "n": n_, "days": D, "mean_excess": mm, "t": t})
    out["quadrants_excess_long"] = pd.DataFrame(res)
    # rises: graded by atsr quintile, h=10 and 3
    for h in [3, 10]:
        g = A[(A["pos"] % h == 0) & (A.r3 > 0)].dropna(subset=["atsr", f"x{h}"]).copy()
        g["q"] = pd.qcut(g["atsr"], 5, labels=False)
        r = []
        for q, s in g.groupby("q"):
            n_, D, mm, t = tstat(s, f"x{h}")
            r.append({"q": q, "atsr_mean": s.atsr.mean(), "n": n_, "mean": mm, "t": t})
        out[f"rise_by_atsr_q_h{h}"] = pd.DataFrame(r)
    # falls graded
    g = A[(A["pos"] % 10 == 0) & (A.r3 < 0)].dropna(subset=["atsr", "x10"]).copy()
    g["q"] = pd.qcut(g["atsr"], 5, labels=False)
    out["fall_by_atsr_q_h10"] = g.groupby("q").agg(atsr=("atsr", "mean"), n=("x10", "size"), mean=("x10", "mean"))
    # trade count jump: rises by tc3 quintile, h=5/10
    for h in [5, 10]:
        g = A[(A["pos"] % h == 0)].dropna(subset=["tc3", f"x{h}", "r3"]).copy()
        g["q"] = pd.qcut(g["tc3"], 5, labels=False)
        g["sgn"] = np.sign(g.r3)
        g["cont"] = g[f"x{h}"] * g["sgn"]
        r = []
        for q, s in g.groupby("q"):
            n_, D, mm, t = tstat(s, "cont")
            r.append({"q": q, "tc3": s.tc3.mean(), "n": n_, "cont_mean": mm, "t": t})
        out[f"continuation_by_tradecount_q_h{h}"] = pd.DataFrame(r)
    # rise_small by trend, coin, year at h10
    g = A[(A["pos"] % 10 == 0) & (A.r3 > 0) & (A.atsr < 0)].dropna(subset=["x10"])
    out["rise_small_by_trend"] = g.groupby("trend")["x10"].agg(["size", "mean"])
    out["rise_small_by_agit"] = g.groupby("agit")["x10"].agg(["size", "mean"])
    out["rise_small_by_coin"] = g.groupby("coin")["x10"].agg(["size", "mean"])
    out["rise_small_by_year"] = g.groupby("year")["x10"].agg(["size", "mean"])
    # correlation atsr vs signed continuation overall
    g = A[A["pos"] % 10 == 0].dropna(subset=["atsr", "x10", "r3"])
    out["spearman_atsr_vs_x10_rises"] = float(stats.spearmanr(g[g.r3 > 0].atsr, g[g.r3 > 0].x10)[0])
    out["spearman_atsr_vs_x10_falls"] = float(stats.spearmanr(g[g.r3 < 0].atsr, g[g.r3 < 0].x10)[0])
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    H = [3, 5, 10]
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
            sd = c.pct_change().rolling(30).std()
            fc = df["forecast"].astype(float)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(df)), "r3": r3, "atsr": atsr,
                              "tc3": tc3, "r3z": r3 / (sd * np.sqrt(3)), "fc": fc,
                              "trend": df["regime_trend"], "agit": df["regime_agitation"],
                              "year": pd.to_datetime(df["timestamp"]).dt.year,
                              "day": pd.to_datetime(df["timestamp"]).dt.floor("D")})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    for h in H:
        g = A[A["pos"] % h == 0]
        dr = g.groupby("coin")[f"f{h}"].mean()
        A[f"x{h}"] = A[f"f{h}"] - A["coin"].map(dr)
        A[f"c{h}"] = A[f"x{h}"] * np.sign(A["r3"])
    def tstat(s, col):
        s = s.dropna(subset=[col])
        if len(s) < 5: return pd.Series({"n": len(s), "days": np.nan, "mean": np.nan, "t": np.nan})
        m = s[col].mean()
        dev = (s[col] - m).groupby(s["day"]).sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / (D - 1)) / len(s)
        return pd.Series({"n": len(s), "days": D, "mean": m, "t": m / se})
    out = {}
    # signed continuation of small-trade moves (both sides), by atsr quintile among all moves
    for h in [5, 10]:
        g = A[A.pos % h == 0].dropna(subset=["atsr", "r3", f"c{h}"]).copy()
        g["q"] = pd.qcut(g["atsr"], 5, labels=False)
        out[f"cont_by_atsr_q_h{h}"] = g.groupby("q").apply(lambda s: tstat(s, f"c{h}")).assign(atsr=g.groupby("q").atsr.mean())
        out[f"spearman_atsr_cont_h{h}"] = float(stats.spearmanr(g.atsr, g[f"c{h}"])[0])
        out[f"spearman_tc3_cont_h{h}"] = float(stats.spearmanr(g.tc3, g[f"c{h}"])[0])
    # trade-count jump continuation: by side and trend, h10
    g = A[A.pos % 10 == 0].dropna(subset=["tc3", "r3", "c10"]).copy()
    g["hi"] = pd.qcut(g["tc3"], 5, labels=False) >= 3
    g["side"] = np.where(g.r3 > 0, "up", "down")
    out["tc_top2q_by_side_h10"] = g[g.hi].groupby("side").apply(lambda s: tstat(s, "c10"))
    out["tc_bottom3q_by_side_h10"] = g[~g.hi].groupby("side").apply(lambda s: tstat(s, "c10"))
    out["tc_top2q_by_trend_h10"] = g[g.hi].groupby("trend").apply(lambda s: tstat(s, "c10"))
    out["tc_top2q_by_year_h10"] = g[g.hi].groupby("year")["c10"].agg(["size", "mean"])
    out["tc_top2q_by_coin_h10"] = g[g.hi].groupby("coin")["c10"].agg(["size", "mean"])
    # tc3 graded within top-2: correlation
    out["spearman_tc3_cont_h10_hi"] = float(stats.spearmanr(g[g.hi].tc3, g[g.hi].c10)[0])
    # small-trade moves both sides by trend h10
    g2 = A[(A.pos % 10 == 0) & (A.atsr < 0)].dropna(subset=["r3", "c10"])
    out["small_moves_cont_by_trend_h10"] = g2.groupby("trend").apply(lambda s: tstat(s, "c10"))
    out["small_moves_cont_by_year_h10"] = g2.groupby("year")["c10"].agg(["size", "mean"])
    # plan forecast size: rises with fc>0 vs fc graded
    g3 = A[(A.pos % 10 == 0) & (A.fc > 0)].dropna(subset=["x10"]).copy()
    g3["fq"] = pd.qcut(g3["fc"], 4, labels=False, duplicates="drop")
    out["plan_fc_quartile_h10"] = g3.groupby("fq").apply(lambda s: tstat(s, "x10")).assign(fc=g3.groupby("fq").fc.mean())
    # size of 3d move graded continuation, h10, for tc3 high
    gg = g[g.hi].copy()
    gg["mz"] = pd.qcut(gg["r3z"].abs(), 3, labels=False)
    out["tc_hi_by_move_size_h10"] = gg.groupby("mz").apply(lambda s: tstat(s, "c10"))
    return out

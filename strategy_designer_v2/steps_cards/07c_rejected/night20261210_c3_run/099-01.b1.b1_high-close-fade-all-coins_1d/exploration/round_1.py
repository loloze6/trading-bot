def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 5, 10]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; h = df["high"].values; l = df["low"].values; o = df["open"].values
            rng = h - l
            cl = np.where(rng > 0, (c - l) / np.where(rng > 0, rng, 1), np.nan)
            n = len(df)
            for i in range(n):
                r = {"coin": coin, "win": w, "i": i, "cl": cl[i],
                     "rc": (df["regime_trend"].iat[i] == "rising") and (df["regime_agitation"].iat[i] == "calm"),
                     "up": c[i] > o[i], "rngpct": rng[i] / c[i],
                     "ret1d": c[i] / c[i-1] - 1 if i > 0 else np.nan,
                     "year": pd.Timestamp(df["timestamp"].iat[i]).year,
                     "wd": pd.Timestamp(df["timestamp"].iat[i]).weekday()}
                for hh in H:
                    r[f"f{hh}"] = c[i+hh] / c[i] - 1 if i + hh < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    # drift per coin per horizon on own grid, all windows
    drift = {}
    for hh in H:
        g = d[(d["i"] % hh == 0)].dropna(subset=[f"f{hh}"])
        drift[hh] = g.groupby("coin")[f"f{hh}"].mean()
    for hh in H:
        d[f"x{hh}"] = d[f"f{hh}"] - d["coin"].map(drift[hh])
    rc = d[d["rc"]].copy()
    rc["q"] = pd.qcut(rc["cl"], 5, labels=False)
    # by quintile, each horizon on its own grid
    tab = {}
    for hh in H:
        g = rc[(rc["i"] % hh == 0)].dropna(subset=[f"x{hh}", "q"])
        tab[f"x{hh}_mean%"] = g.groupby("q")[f"x{hh}"].mean() * 100
        tab[f"n{hh}"] = g.groupby("q")[f"x{hh}"].size()
    out["rc_by_cl_quintile_excess"] = pd.DataFrame(tab).round(3)
    # top minus bottom quintile t per horizon
    tt = []
    for hh in H:
        g = rc[(rc["i"] % hh == 0)].dropna(subset=[f"x{hh}", "q"])
        a = g[g["q"] == 4][f"x{hh}"]; b = g[g["q"] == 0][f"x{hh}"]
        t = stats.ttest_ind(a, b, equal_var=False)
        cor = stats.spearmanr(g["cl"], g[f"x{hh}"])
        tt.append({"h": hh, "top-bot%": (a.mean() - b.mean()) * 100, "t": t.statistic, "spearman": cor.correlation, "sp_p": cor.pvalue, "n": len(g)})
    out["rc_top_minus_bottom_by_h"] = pd.DataFrame(tt).round(3)
    g = rc[rc["i"] % 2 == 0].dropna(subset=["x2", "q"])
    out["rc_h2_by_coin_q"] = (g.groupby(["coin", "q"])["x2"].mean().unstack() * 100).round(2)
    out["rc_h2_by_year_q"] = (g.groupby(["year", "q"])["x2"].mean().unstack() * 100).round(2)
    out["rc_h2_by_updown_q"] = (g.groupby(["up", "q"])["x2"].agg(["mean", "size"]).unstack(0)).round(4)
    g["rq"] = pd.qcut(g["rngpct"], 3, labels=False)
    out["rc_h2_by_range_q"] = (g.groupby(["rq", "q"])["x2"].mean().unstack() * 100).round(2)
    g["mq"] = pd.qcut(g["ret1d"], 5, labels=False)
    out["rc_h2_by_ret1d_quintile"] = g.groupby("mq")["x2"].agg(["mean", "size"]).round(4)
    out["rc_h2_raw_total_by_q"] = (g.groupby("q")["f2"].mean() * 100).round(3)
    # all regimes, for comparison
    a = d[(d["i"] % 2 == 0)].dropna(subset=["x2", "cl"]).copy()
    a["q"] = pd.qcut(a["cl"], 5, labels=False)
    a["reg"] = np.where(a["rc"], "rc", "other")
    out["all_h2_by_reg_q"] = (a.groupby(["reg", "q"])["x2"].mean().unstack() * 100).round(3)
    return out

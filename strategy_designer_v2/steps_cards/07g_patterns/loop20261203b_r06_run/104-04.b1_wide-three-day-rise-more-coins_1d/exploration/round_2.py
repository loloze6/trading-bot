def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; hi = b["high"]; lo = b["low"]
            rng = (hi - lo) / c
            mr20 = rng.rolling(20).mean()
            sd20 = c.pct_change().rolling(20).std()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "f3": c.shift(-3) / c - 1, "f5": c.shift(-5) / c - 1, "f10": c.shift(-10) / c - 1,
                "r3": c.pct_change(3),
                "r3s": c.pct_change(3) / (sd20 * np.sqrt(3)),
                "rng3": (hi.rolling(3).max() - lo.rolling(3).min()) / c / mr20,
                "clv3": (c - lo.rolling(3).min()) / (hi.rolling(3).max() - lo.rolling(3).min()).replace(0, np.nan),
                "dhi20": c / hi.rolling(20).max() - 1,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
            })
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    for h in [3, 5, 10]:
        drift = d[d.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        d[f"ex{h}"] = d[f"f{h}"] - d["coin"].map(drift)
    # r3s quintiles at h=5 grid, all offsets 0..4 to check stability
    res = {}
    for off in range(5):
        g = d[((d.pos - off) % 5 == 0) & d.ra].dropna(subset=["r3s", "ex5"])
        q = pd.qcut(g.r3s, 5, labels=False)
        m = g.groupby(q)["ex5"].mean()
        rho = stats.spearmanr(g.r3s, g.ex5).correlation
        res[f"off{off}"] = list(m.round(4)) + [round(rho, 3), len(g)]
    out["r3s_quintile_ex5_by_offset(q0..q4,rho,n)"] = pd.DataFrame(res, index=["q0","q1","q2","q3","q4","rho","n"]).T
    # horizons, offset 0
    hz = {}
    for h in [3, 5, 10]:
        g = d[(d.pos % h == 0) & d.ra].dropna(subset=["r3s", f"ex{h}"])
        pos = g[g.r3s > 0]; neg = g[g.r3s <= 0]
        rho_pos = stats.spearmanr(pos.r3s, pos[f"ex{h}"]).correlation
        hz[h] = {"n": len(g), "neg_mean": neg[f"ex{h}"].mean(), "pos_mean": pos[f"ex{h}"].mean(),
                 "t_pos_neg": stats.ttest_ind(pos[f"ex{h}"], neg[f"ex{h}"], equal_var=False).statistic,
                 "rho_all": stats.spearmanr(g.r3s, g[f"ex{h}"]).correlation, "rho_within_pos": rho_pos}
    out["r3s_by_horizon"] = pd.DataFrame(hz).T
    # by coin and by window, sign split, h=5 offset 0
    g = d[(d.pos % 5 == 0) & d.ra].dropna(subset=["r3s", "ex5"]).copy()
    g["up"] = g.r3s > 0
    out["coin_up_vs_down_ex5"] = g.pivot_table(index="coin", columns="up", values="ex5", aggfunc=["mean", "count"])
    out["window_up_vs_down_ex5"] = g.pivot_table(index="win", columns="up", values="ex5", aggfunc="mean")
    # rng3 x clv3 interaction
    x = g.dropna(subset=["rng3", "clv3"]).copy()
    x["wide"] = x.rng3 > x.rng3.median(); x["high_close"] = x.clv3 > 0.5
    out["rng3_x_clv3_ex5"] = x.pivot_table(index="wide", columns="high_close", values="ex5", aggfunc=["mean", "count"])
    # among negative r3: graded? deeper fall -> worse?
    n = g[~g.up]
    out["within_neg_rho_r3s_ex5"] = f"rho {stats.spearmanr(n.r3s, n.ex5).correlation:.3f} n {len(n)}"
    return out

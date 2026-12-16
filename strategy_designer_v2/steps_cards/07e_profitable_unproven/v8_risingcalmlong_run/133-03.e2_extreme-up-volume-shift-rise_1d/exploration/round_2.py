def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    H = (5, 10, 20)
    drift = {h: {} for h in H}
    for coin, wins in data["bars"].items():
        for h in H:
            vals = []
            for w, b in wins.items():
                c = b["close"].astype(float).values
                idx = np.arange(0, len(c) - h, h)
                vals += list(c[idx + h] / c[idx] - 1)
            drift[h][coin] = np.mean(vals)
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            up = (c > c.shift(1)).astype(float)
            b["coin"] = coin; b["win"] = w
            b["reg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for p in (10, 20, 40):
                b[f"us{p}"] = (v * up).rolling(p).sum() / v.rolling(p).sum()
            b["dayshare10"] = up.rolling(10).mean()
            b["vtilt10"] = b["us10"] - b["dayshare10"]
            b["ret10"] = c / c.shift(10) - 1
            b["ret20"] = c / c.shift(20) - 1
            b["sd20"] = (c / c.shift(1) - 1).rolling(20).std()
            b["ret10s"] = b["ret10"] / (b["sd20"] * np.sqrt(10))
            for h in H:
                b[f"x{h}"] = c.shift(-h) / c - 1 - drift[h][coin]
                b[f"g{h}"] = (np.arange(len(b)) % h) == 0
            b["ts"] = b["timestamp"]
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B["reg"]].copy()

    def ctt(df, col):
        d = df.groupby("ts")[col].apply(lambda s: (s - df[col].mean()).sum())
        D = len(d); n = len(df)
        se = np.sqrt((d ** 2).sum() * D / (D - 1)) / n
        return df[col].mean() / se, D

    res = []
    for sig in ("us10", "us20", "us40", "dayshare10", "vtilt10", "ret10", "ret10s"):
        for h in H:
            g = R[R[f"g{h}"] & R[sig].notna() & R[f"x{h}"].notna()].copy()
            g["q"] = pd.qcut(g[sig].rank(method="first"), 5, labels=False)
            top = g[g.q == 4]
            t, D = ctt(top, f"x{h}")
            rho = stats.spearmanr(g[sig], g[f"x{h}"])[0]
            res.append({"sig": sig, "h": h, "n": len(g), "q0_%": g[g.q == 0][f"x{h}"].mean()*100,
                        "q4_%": top[f"x{h}"].mean()*100, "q4_t": t, "q4_days": D, "spear": rho})
    out["signals"] = pd.DataFrame(res).set_index(["sig", "h"]).round(3)

    # us10 after removing ret10s (residual), h=10 and 20
    part = []
    for h in (10, 20):
        g = R[R[f"g{h}"]].dropna(subset=["us10", "ret10s", f"x{h}"]).copy()
        sl = np.polyfit(g["ret10s"], g["us10"], 1)
        g["res"] = g["us10"] - np.polyval(sl, g["ret10s"])
        X = np.column_stack([np.ones(len(g)), (g["us10"]-g["us10"].mean())/g["us10"].std(),
                             (g["ret10s"]-g["ret10s"].mean())/g["ret10s"].std()])
        beta, *_ = np.linalg.lstsq(X, g[f"x{h}"].values, rcond=None)
        g["q"] = pd.qcut(g["res"].rank(method="first"), 5, labels=False)
        qm = g.groupby("q")[f"x{h}"].mean()*100
        part.append({"h": h, "n": len(g), "corr_us_ret": np.corrcoef(g.us10, g.ret10s)[0,1],
                     "b_us_pct": beta[1]*100, "b_ret_pct": beta[2]*100,
                     "res_q0": qm[0], "res_q2": qm[2], "res_q4": qm[4]})
    out["us10_vs_ret10"] = pd.DataFrame(part).round(3)

    # robustness of us10 top quintile, h=10: by coin and window halves
    g = R[R["g10"]].dropna(subset=["us10", "x10"]).copy()
    cut = g["us10"].quantile(0.8)
    g["top"] = g["us10"] >= cut
    out["us10_top_by_coin_h10"] = g.groupby(["coin", "top"])["x10"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"]*100).unstack()
    wn = g["win"].str[1:].astype(int)
    g["half"] = np.where(wn <= 10, "w1-w10", "w11-w18")
    out["us10_top_by_half_h10"] = g.groupby(["half", "top"])["x10"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"]*100).unstack()
    out["us10_cut"] = float(cut)

    # book: daily contribution by whether us10 top fifth at close
    R["r1"] = R.groupby(["coin", "win"])["close"].shift(-1) / R["close"] - 1
    R["pos"] = R["postRebalance_current_allocation"].astype(float)
    R["contrib"] = R["pos"] * R["r1"]
    R["usq"] = pd.qcut(R["us10"].rank(method="first"), 5, labels=False)
    out["book_by_us10_quint"] = R.groupby("usq").agg(days=("contrib", "size"), contrib_sum=("contrib", "sum"),
        in_pos=("pos", lambda s: (s > 0).mean()), r1_bps=("r1", lambda s: s.mean()*1e4))
    return out

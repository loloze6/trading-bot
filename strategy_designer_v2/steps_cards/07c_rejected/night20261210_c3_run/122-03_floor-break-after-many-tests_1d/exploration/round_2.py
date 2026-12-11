def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 5, 10, 20]
    bars = data["bars"]
    drift = {}; sd = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs.extend(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs); sd[(c, h)] = np.std(rs, ddof=1)
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            lo = b["low"].values; cl = b["close"].values; n = len(b)
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(b["timestamp"])
            fl = {N: pd.Series(lo).shift(1).rolling(N).min().values for N in (5, 10, 20)}
            for t in range(20, n):
                if not rc[t]:
                    continue
                d = {"coin": c, "win": w, "t": t, "year": ts.iloc[t].year,
                     "day": ts.iloc[t].normalize(), "r20": cl[t] / cl[t-20] - 1}
                for N in (5, 10, 20):
                    d[f"b{N}"] = cl[t] < fl[N][t]
                    d[f"dep{N}"] = cl[t] / fl[N][t] - 1
                for h in H:
                    if t + h < n:
                        d[f"u{h}"] = -(cl[t+h] / cl[t] - 1 - drift[(c, h)])
                        d[f"z{h}"] = d[f"u{h}"] / sd[(c, h)]
                rows.append(d)
    df = pd.DataFrame(rows)
    def tday(s, col):
        s = s.dropna(subset=[col])
        if len(s) < 3: return len(s), np.nan, np.nan, 0
        m = s[col].mean()
        dev = s.groupby("day")[col].apply(lambda x: (x - m).sum())
        se = np.sqrt((dev**2).sum()) / len(s)
        return len(s), m, m / se, s.day.nunique()
    def grid(mask, h):
        s = df[mask].copy(); s["cell"] = s.t // h
        return s.sort_values("t").groupby(["coin", "win", "cell"]).head(1)
    res = []
    for N in (5, 10, 20):
        for h in H:
            for name, m in [("break", df[f"b{N}"]), ("other", ~df[f"b{N}"])]:
                g = grid(m, h)
                n_, mu, t_, nd = tday(g, f"u{h}")
                res.append({"N": N, "h": h, "grp": name, "n": n_, "days": nd, "mean": mu, "t": t_,
                            "z": g[f"z{h}"].mean()})
    out = {"by_N_h": pd.DataFrame(res)}
    # grading in 10-day-low breaks
    for N in (10, 20):
        cor = {}
        for h in (1, 5, 10, 20):
            g = grid(df[f"b{N}"], h).dropna(subset=[f"u{h}"])
            cor[f"h{h}_r20"] = stats.spearmanr(g.r20, g[f"u{h}"])[0]
            cor[f"h{h}_dep"] = stats.spearmanr(g[f"dep{N}"], g[f"u{h}"])[0]
            cor[f"h{h}_n"] = len(g)
        out[f"spearman_N{N}"] = pd.Series(cor)
    g = grid(df["b10"], 10)
    g["r20bin"] = pd.qcut(g.r20, 3)
    out["N10_h10_by_r20"] = g.groupby("r20bin")[["u1", "u10"]].agg(["mean", "count"])
    out["N10_h10_by_coin"] = g.groupby("coin")[["u10"]].agg(["mean", "count"])
    out["N10_h10_by_year"] = g.groupby("year")[["u10"]].agg(["mean", "count"])
    g = grid(df["b10"], 20)
    out["N10_h20_by_coin"] = g.groupby("coin")[["u20"]].agg(["mean", "count"])
    out["N10_h20_by_year"] = g.groupby("year")[["u20"]].agg(["mean", "count"])
    return out

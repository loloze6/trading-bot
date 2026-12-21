def explore(data):
    import numpy as np, pandas as pd
    rows = []
    h = 3
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values; v = b["volume"].values
            ph = pd.Series(hi).shift(1).rolling(6).max().values
            rng = pd.Series(hi - lo).shift(1).rolling(30).mean().values
            vr = v / pd.Series(v).shift(1).rolling(30).mean().values
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            allr = [c[i + h] / c[i] - 1 for i in range(0, n - h, h)]
            for i in range(0, n - h, h):
                rows.append((coin, w, c[i + h] / c[i] - 1, (c[i] - ph[i]) / rng[i], vr[i],
                             (hi[i] - c[i]) / max(hi[i] - lo[i], 1e-12), b["regime_trend"].iloc[i],
                             ts.iloc[i].floor("D"), ts.iloc[i].year, int(w[1:])))
    df = pd.DataFrame(rows, columns=["coin", "w", "ret", "cabove", "vr", "wick", "trend", "day", "year", "wn"])
    df["drift"] = df.groupby("coin")["ret"].transform("mean")
    df["um"] = df["ret"] - df["drift"]
    df = df.dropna(subset=["cabove", "vr"])

    def stat(g):
        x = g["um"]; m = x.mean()
        d = (x - m).groupby(g["day"]).sum()
        se = np.sqrt((d ** 2).sum()) / len(x) if len(x) > 1 else np.nan
        return pd.Series({"n": len(x), "days": g["day"].nunique(), "mean_um_%": 100 * m, "t": m / se if se else np.nan})

    out = {}
    b3 = df[df.cabove > 0].copy()
    b3["dq"] = pd.qcut(b3.cabove, 3, labels=False)
    b3["vq"] = pd.qcut(b3.vr, 3, labels=False)
    out["depth tercile x volume tercile"] = b3.groupby(["dq", "vq"]).apply(stat)
    b3["vq5"] = pd.qcut(b3.vr, 5, labels=False)
    out["volume quintile"] = b3.groupby("vq5").apply(stat)
    b3["score"] = b3.cabove.rank(pct=True) + b3.vr.rank(pct=True)
    b3["sq"] = pd.qcut(b3.score, 5, labels=False)
    out["depth+volume score quintile"] = b3.groupby("sq").apply(stat)
    top = b3[b3.vq == 2]
    out["high volume breakouts by year"] = top.groupby("year").apply(stat)
    out["high volume breakouts by coin"] = top.groupby("coin").apply(stat)
    out["high volume breakouts by trend"] = top.groupby("trend").apply(stat)
    out["high volume breakouts, window half"] = top.groupby(top.wn > 9).apply(stat)
    # graded: correlation of um with vr among breakouts
    from scipy import stats as st
    r = st.spearmanr(b3.vr, b3.um)
    out["spearman vr vs um (breakouts)"] = f"rho {r.correlation:.4f} p {r.pvalue:.4g} n {len(b3)}"
    r2 = st.spearmanr(b3.cabove * b3.vr, b3.um)
    out["spearman depth*vr vs um"] = f"rho {r2.correlation:.4f} p {r2.pvalue:.4g}"
    # non-breakout high volume bars, for comparison
    nb = df[(df.cabove <= 0)].copy()
    nb["vq"] = pd.qcut(nb.vr, 3, labels=False)
    out["non-breakout bars by volume tercile (long)"] = nb.groupby("vq").apply(stat)
    return out

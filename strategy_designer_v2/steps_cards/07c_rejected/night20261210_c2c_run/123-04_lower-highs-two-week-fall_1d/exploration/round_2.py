def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [3, 7, 14]
    rows = []
    for coin, ws in bars.items():
        drift = {}
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rs) if rs else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            hi = df["high"].values; c = df["close"].values; lo = df["low"].values
            n = len(df)
            run = np.zeros(n); start_hi = hi.copy()
            for i in range(1, n):
                if hi[i] < hi[i - 1]:
                    run[i] = run[i - 1] + 1; start_hi[i] = start_hi[i - 1]
                else:
                    start_hi[i] = hi[i]
            rng = pd.Series(hi - lo).rolling(20, min_periods=10).mean().values
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            for i in range(n):
                if not fa[i]:
                    continue
                r = {"coin": coin, "w": w, "pos": i, "run": run[i],
                     "year": str(df["timestamp"].iloc[i])[:4],
                     "drop": (start_hi[i] - hi[i]) / rng[i] if rng[i] > 0 else np.nan,
                     "clv": (c[i] - lo[i]) / (hi[i] - lo[i]) if hi[i] > lo[i] else np.nan,
                     "below20": c[i] / np.max(hi[max(0, i - 19):i + 1]) - 1,
                     "ret14p": c[i] / c[i - 14] - 1 if i >= 14 else np.nan}
                for h in H:
                    r[f"x{h}"] = (c[i + h] / c[i] - 1 - drift[h]) if i + h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    out["fa bars by coin and year"] = d.groupby(["coin", "year"]).size().unstack(fill_value=0)
    out["fa windows count"] = int(d[["coin", "w"]].drop_duplicates().shape[0])
    for h in H:
        g = d[d.pos % h == 0].dropna(subset=[f"x{h}"])
        out[f"fa all h{h}"] = f"n {len(g)} mean {g[f'x{h}'].mean():.4f} t {stats.ttest_1samp(g[f'x{h}'], 0).statistic:.2f}"
        out[f"fa h{h} by year"] = g.groupby("year")[f"x{h}"].agg(["count", "mean"])
        for v in ["drop", "clv", "below20", "ret14p"]:
            gg = g.dropna(subset=[v])
            if len(gg) > 5:
                sl = stats.linregress(gg[v], gg[f"x{h}"])
                out[f"h{h} slope on {v}"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(gg)}"
    g = d[(d.pos % 7 == 0) & (d.run >= 1)].dropna(subset=["x7", "drop"]).copy()
    g["q"] = pd.qcut(g["drop"], 3, labels=False, duplicates="drop")
    out["h7 in runs by drop tercile"] = g.groupby("q")[["x7", "drop"]].mean().assign(n=g.groupby("q").size())
    g = d[d.pos % 7 == 0].dropna(subset=["x7", "below20"]).copy()
    g["q"] = pd.qcut(g["below20"], 4, labels=False)
    out["h7 by depth below 20d high quartile"] = g.groupby("q")[["x7", "below20"]].mean().assign(n=g.groupby("q").size())
    return out

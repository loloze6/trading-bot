import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    H = [5, 10]
    drift = {}
    rows = []
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; lo = df["low"].values; f = df["forecast"].values
            n = len(df)
            # swing lows: low under 2 before, not above 2 after, confirmed 2 bars later
            piv = np.zeros(n, bool)
            for j in range(2, n - 2):
                if lo[j] < lo[j-1] and lo[j] < lo[j-2] and lo[j] <= lo[j+1] and lo[j] <= lo[j+2]:
                    piv[j] = True
            seen = set()
            for i in range(n):
                if f[i] > -2:
                    continue
                cell = i // 5
                if cell in seen:
                    continue
                seen.add(cell)
                js = [j for j in range(max(0, i - 90), i - 1) if piv[j]]
                levels = lo[js] if js else np.array([])
                below = levels[levels <= c[i] * 1.015]
                ref = below.max() if len(below) else np.nan
                cnt = int(np.sum(np.abs(levels / ref - 1) <= 0.015)) if len(below) else 0
                minlev = levels.min() if len(levels) else np.nan
                r = {"coin": coin, "day": str(df["timestamp"].iloc[i])[:10], "cnt": cnt,
                     "dist": c[i] / ref - 1 if len(below) else np.nan,
                     "broke": float(c[i] < ref) if len(below) else np.nan,
                     "at90low": float(c[i] <= minlev * 1.015) if len(levels) else np.nan,
                     "p5": c[i] / c[i-5] - 1 if i >= 5 else np.nan,
                     "p10": c[i] / c[i-10] - 1 if i >= 10 else np.nan,
                     "fc": abs(f[i])}
                for h in H:
                    r[f"u{h}"] = -(c[i+h]/c[i] - 1 - drift[(coin, h)]) if i + h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)

    def ct(x, col):
        x = x.dropna(subset=[col])
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean": np.nan, "t": np.nan})
        g = x.groupby("day")[col].sum() - x.groupby("day")[col].size() * x[col].mean()
        G = len(g)
        se = np.sqrt((g**2).sum() * G / (G - 1)) / len(x)
        return pd.Series({"n": len(x), "mean": x[col].mean(), "t": x[col].mean() / se})

    out = {}
    d["cntg"] = d["cnt"].clip(upper=5)
    out["by_count_u5"] = d.groupby("cntg").apply(lambda x: ct(x, "u5"))
    out["by_count_u10"] = d.groupby("cntg").apply(lambda x: ct(x, "u10"))
    out["by_broke_u5"] = d.groupby("broke").apply(lambda x: ct(x, "u5"))
    out["by_at90low_u5"] = d.groupby("at90low").apply(lambda x: ct(x, "u5"))
    out["corr_spearman"] = d[["cnt", "dist", "p5", "p10", "fc", "u5", "u10"]].corr(method="spearman")
    d["p10q"] = pd.qcut(d["p10"].rank(method="first"), 3, labels=["deep", "mid", "small"])
    out["by_past10_u5"] = d.groupby("p10q").apply(lambda x: ct(x, "u5"))
    d["p5q"] = pd.qcut(d["p5"].rank(method="first"), 3, labels=["deep", "mid", "small"])
    out["by_past5_u10"] = d.groupby("p5q").apply(lambda x: ct(x, "u10"))
    out["p5_terciles_edges"] = d.groupby("p5q")["p5"].agg(["min", "max", "mean"])
    return out

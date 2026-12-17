import numpy as np, pandas as pd

def explore(data):
    H = [5, 10, 20]
    bars = data["bars"]
    drift = {}
    for c in bars:
        for h in H:
            rs = []
            for w, df in bars[c].items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True)
            hi = df["high"].values; lo = df["low"].values; cl = df["close"].values
            n = len(df)
            trd = df["regime_trend"].values; agi = df["regime_agitation"].values
            sh = [i for i in range(2, n - 2) if hi[i] == hi[i - 2:i + 3].max()]
            sl = [i for i in range(2, n - 2) if lo[i] == lo[i - 2:i + 3].min()]
            for t in range(92, n):
                for kind, piv, arr in (("high", sh, hi), ("low", sl, lo)):
                    lv = [arr[i] for i in piv if t - 90 <= i and i + 2 <= t - 1]
                    if not lv:
                        continue
                    lv = np.array(lv)
                    if kind == "high":
                        crossed = lv[(cl[t] > lv) & (cl[t - 1] <= lv)]
                        if len(crossed) == 0: continue
                        L = crossed.max(); sgn = 1
                    else:
                        crossed = lv[(cl[t] < lv) & (cl[t - 1] >= lv)]
                        if len(crossed) == 0: continue
                        L = crossed.min(); sgn = -1
                    tc = int((np.abs(lv / L - 1) <= 0.02).sum())
                    r = {"coin": c, "win": w, "t": t, "kind": kind, "touch": tc,
                         "trend": trd[t], "agit": agi[t],
                         "day": pd.Timestamp(df["timestamp"].iloc[t]).floor("D")}
                    for h in H:
                        if t + h < n:
                            r[f"x{h}"] = sgn * (cl[t + h] / cl[t] - 1 - drift[(c, h)])
                    rows.append(r)
    E = pd.DataFrame(rows)

    def grid(g, h):
        g = g.dropna(subset=[f"x{h}"]).copy()
        g["cell"] = g["t"] // h
        return g.groupby(["coin", "win", "cell"]).first().reset_index()

    def summ(g, h):
        g = grid(g, h); x = g[f"x{h}"]
        if len(x) < 2: return pd.Series({"n": len(x)})
        d = g.groupby("day")[f"x{h}"].sum(); k = g.groupby("day").size(); D = len(d)
        se = np.sqrt((d - x.mean() * k).pow(2).sum() * D / (D - 1)) / len(x)
        return pd.Series({"n": len(x), "days": D, "mean%": 100 * x.mean(),
                          "median%": 100 * x.median(), "t": x.mean() / se,
                          "hit%": 100 * (x > 0).mean()})

    def slope(g, h):
        g = grid(g, h); x = g[f"x{h}"].values; z = g["touch"].clip(upper=5).values.astype(float)
        zc = z - z.mean(); b = (zc * x).sum() / (zc ** 2).sum()
        res = x - x.mean() - b * zc
        g = g.assign(s=zc * res)
        d = g.groupby("day")["s"].sum(); D = len(d)
        se = np.sqrt((d ** 2).sum() * D / (D - 1)) / (zc ** 2).sum()
        rk = pd.Series(z).rank().values
        return pd.Series({"n": len(x), "slope%/touch": 100 * b, "t": b / se,
                          "spearman": pd.Series(rk).corr(pd.Series(x).rank())})

    out = {}
    for kind in ("low", "high"):
        out[f"{kind} slope on touch"] = pd.DataFrame({h: slope(E[E.kind == kind], h) for h in H}).T.round(3)
    E["tb"] = np.where(E.touch >= 3, "3+", np.where(E.touch == 2, "2", "1"))
    for h in H:
        out[f"by kind x touch h{h}"] = E.groupby(["kind", "tb"]).apply(lambda g: summ(g, h)).round(3)
    lo3 = E[(E.kind == "low") & (E.touch >= 3)]
    out["low3+ by trend h10"] = lo3.groupby("trend").apply(lambda g: summ(g, 10)).round(3)
    out["low3+ by agit h10"] = lo3.groupby("agit").apply(lambda g: summ(g, 10)).round(3)
    out["low3+ by coin h10"] = lo3.groupby("coin").apply(lambda g: summ(g, 10)).round(3)
    lo12 = E[(E.kind == "low") & (E.touch <= 2)]
    out["low1-2 by trend h10"] = lo12.groupby("trend").apply(lambda g: summ(g, 10)).round(3)
    return out

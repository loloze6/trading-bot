import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [1, 3, 5, 10, 20]
    bars = data["bars"]

    # Each coin's normal drift: mean return over h bars on non-overlapping
    # stretches of all its windows together.
    drift = {}
    for c in bars:
        for h in H:
            rs = []
            for w, df in bars[c].items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan

    # Rebuild every break of a swing level from the bars, inside each window.
    rows = []
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True)
            hi = df["high"].values; lo = df["low"].values; cl = df["close"].values
            n = len(df)
            trd = df["regime_trend"].values; agi = df["regime_agitation"].values
            # A swing point is the extreme of 5 bars; it is known 2 bars later.
            sh = [i for i in range(2, n - 2) if hi[i] == hi[i - 2:i + 3].max()]
            sl = [i for i in range(2, n - 2) if lo[i] == lo[i - 2:i + 3].min()]
            for t in range(92, n):
                for kind, piv, arr in (("high", sh, hi), ("low", sl, lo)):
                    lv = [arr[i] for i in piv if t - 90 <= i and i + 2 <= t - 1]
                    if not lv:
                        continue
                    lv = np.array(lv)
                    if kind == "high":
                        # Up-break: close crosses above a swing high it was at or under.
                        crossed = lv[(cl[t] > lv) & (cl[t - 1] <= lv)]
                        if len(crossed) == 0:
                            continue
                        L = crossed.max()
                        sgn = 1
                    else:
                        # Down-break: the mirror, through a swing low.
                        crossed = lv[(cl[t] < lv) & (cl[t - 1] >= lv)]
                        if len(crossed) == 0:
                            continue
                        L = crossed.min()
                        sgn = -1
                    # Touch count: swing points within 2 % of the crossed level.
                    tc = int((np.abs(lv / L - 1) <= 0.02).sum())
                    margin = sgn * (cl[t] / L - 1)
                    r = {"coin": c, "win": w, "t": t, "kind": kind, "touch": tc,
                         "margin": margin, "trend": trd[t], "agit": agi[t],
                         "year": pd.Timestamp(df["timestamp"].iloc[t]).year,
                         "day": pd.Timestamp(df["timestamp"].iloc[t]).floor("D")}
                    for h in H:
                        if t + h < n:
                            r[f"r{h}"] = cl[t + h] / cl[t] - 1
                            # Excess over the coin's drift, in the break's direction.
                            r[f"x{h}"] = sgn * (r[f"r{h}"] - drift[(c, h)])
                    rows.append(r)
    E = pd.DataFrame(rows)
    E["tb"] = pd.cut(E["touch"], [0, 1, 2, 3, 100], labels=["1", "2", "3", "4+"])

    def summ(g, h=5):
        # One case per 5-bar grid cell, per coin and window; a day's cases summed.
        g = g.dropna(subset=[f"x{h}"]).copy()
        g["cell"] = g["t"] // h
        g = g.groupby(["coin", "win", "cell"]).first().reset_index()
        x = g[f"x{h}"]
        d = g.groupby("day")[f"x{h}"].sum()
        D = len(d)
        se = np.sqrt((d - d.sum() / len(x) * g.groupby("day").size()).pow(2).sum() * D / (D - 1)) / len(x) if D > 1 else np.nan
        return pd.Series({"n": len(x), "days": D, "mean%": 100 * x.mean(),
                          "t": x.mean() / se if se else np.nan,
                          "hit%": 100 * (x > 0).mean()})

    out = {}
    for h in H:
        out[f"by kind x touch, h{h}"] = E.groupby(["kind", "tb"], observed=True).apply(lambda g: summ(g, h)).round(3)
    up3 = E[(E.kind == "high") & (E.touch >= 3)]
    out["up3 by trend h5"] = up3.groupby("trend").apply(summ).round(3)
    out["up3 by agit h5"] = up3.groupby("agit").apply(summ).round(3)
    out["up3 by coin h5"] = up3.groupby("coin").apply(summ).round(3)
    out["up3 by year h5"] = up3.groupby("year").apply(summ).round(3)
    up = E[E.kind == "high"].copy()
    up["mq"] = pd.qcut(up["margin"], 4, labels=False, duplicates="drop")
    out["up all by margin quartile h5"] = up.groupby("mq").apply(summ).round(3)
    dn = E[E.kind == "low"]
    out["down all by trend h5"] = dn.groupby("trend").apply(summ).round(3)
    out["up all by trend h5"] = up.groupby("trend").apply(summ).round(3)
    return out

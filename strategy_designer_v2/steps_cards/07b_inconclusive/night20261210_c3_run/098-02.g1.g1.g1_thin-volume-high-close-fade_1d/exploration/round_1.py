import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    H = [1, 2, 3, 5]
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            c = b["close"].values
            n = len(c)
            for h in H:
                idx = np.arange(0, n - h, h)
                allr[h].extend(list(c[idx + h] / c[idx] - 1))
        drift[coin] = {h: np.mean(allr[h]) for h in H}
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values
            v = b["volume"].astype(float)
            vr = (v / v.shift(1).rolling(20).mean() - 1).values
            rng = hi - lo
            loc = np.where(rng > 0, (c - lo) / rng, np.nan)
            n = len(c)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n - 2, 2):
                if not (b["forecast"].iloc[i] < 0):
                    continue
                r = {"coin": coin, "win": w, "day": ts.iloc[i].floor("D"),
                     "year": ts.iloc[i].year, "fc": b["forecast"].iloc[i],
                     "loc": loc[i], "vr": vr[i],
                     "ret1d": c[i] / c[i-1] - 1 if i > 0 else np.nan}
                for h in H:
                    if i + h < n:
                        r[f"u{h}"] = -((c[i+h] / c[i] - 1) - drift[coin][h])
                        r[f"t{h}"] = -(c[i+h] / c[i] - 1)
                rows.append(r)
    df = pd.DataFrame(rows)

    def summ(g, col="u2"):
        g = g.dropna(subset=[col])
        d = g.groupby("day")[col].sum()
        m = g[col].mean()
        nd = len(d)
        se = np.sqrt((( d - d*0) .pipe(lambda s: ((g.assign(dev=g[col]-m).groupby("day")["dev"].sum())**2).sum()))) / len(g) if len(g) > 1 else np.nan
        return pd.Series({"n": len(g), "days": nd, "mean%": 100*m, "t": m/se if se and se > 0 else np.nan})

    out = {}
    out["all_by_h"] = pd.DataFrame({h: summ(df, f"u{h}") for h in H}).T
    out["total_by_h"] = pd.DataFrame({h: summ(df, f"t{h}") for h in H}).T
    df["fcq"] = pd.qcut(df["fc"].abs().rank(method="first"), 3, labels=["lo", "mid", "hi"])
    df["locq"] = pd.qcut(df["loc"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    df["vrq"] = pd.qcut(df["vr"].rank(method="first"), 3, labels=["thinnest", "mid", "near_avg"])
    df["r1q"] = pd.qcut(df["ret1d"].rank(method="first"), 3, labels=["down", "flat", "up"])
    for k in ["fcq", "locq", "vrq", "r1q", "coin", "year"]:
        out["by_" + k] = df.groupby(k).apply(summ)
    out["loc_x_vr"] = df.groupby(["locq", "vrq"]).apply(summ)
    out["by_win"] = df.groupby("win").apply(summ)
    out["corr_u2"] = pd.Series({k: stats.spearmanr(df[k], df["u2"], nan_policy="omit")[0] for k in ["loc", "vr", "ret1d"]}).append(pd.Series({"absfc": stats.spearmanr(df["fc"].abs(), df["u2"], nan_policy="omit")[0]})) if hasattr(pd.Series, "append") else pd.Series({k: stats.spearmanr(df[k], df["u2"], nan_policy="omit")[0] for k in ["loc", "vr", "ret1d"]})
    return out

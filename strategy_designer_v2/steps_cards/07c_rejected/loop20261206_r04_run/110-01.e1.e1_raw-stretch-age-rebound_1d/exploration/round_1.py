import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c = b["open"], b["high"], b["low"], b["close"]
            r1 = c.pct_change()
            vol20 = r1.rolling(20, min_periods=10).std()
            atr = (h - l).rolling(14, min_periods=7).mean()
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).astype(int)
            grp = (fa != fa.shift()).cumsum()
            age = fa.groupby(grp).cumsum()
            lowsh = (np.minimum(o, c) - l)
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "fa": fa, "age": age,
                "shadow_atr": lowsh / atr,
                "shadow_vol": lowsh / c / vol20,
                "clpos": (c - l) / (h - l).replace(0, np.nan),
                "range_atr": (h - l) / atr,
                "ret1": r1 / vol20,
                "ret5p": (c / c.shift(5) - 1) / (vol20 * np.sqrt(5)),
                "ret20p": (c / c.shift(20) - 1) / (vol20 * np.sqrt(20)),
            })
            for hz in [1, 3, 5, 10, 20]:
                d[f"f{hz}"] = c.shift(-hz) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["year"] = D["ts"].dt.year
    D["day"] = D["ts"].dt.floor("D")
    out = {}
    out["fa share by coin"] = D.groupby("coin")["fa"].agg(["mean", "sum"])

    def clustered(y, x, day):
        X = np.column_stack([np.ones(len(x)), x])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in pd.Series(np.arange(len(y))).groupby(day.values):
            g = (X[idx.values] * e[idx.values][:, None]).sum(0)
            S += np.outer(g, g)
        V = XtXi @ S @ XtXi
        return beta[1], beta[1] / np.sqrt(V[1, 1]), len(y)

    res = []
    for hz in [1, 3, 5, 10, 20]:
        G = D[D["pos"] % hz == 0].copy()
        drift = G.groupby("coin")[f"f{hz}"].mean()
        sd = G.groupby("coin")[f"f{hz}"].std()
        G["ex"] = (G[f"f{hz}"] - G["coin"].map(drift)) / G["coin"].map(sd)
        F = G[(G["fa"] == 1)]
        out_fa = F["ex"].dropna()
        for var in ["age", "shadow_atr", "shadow_vol", "clpos", "range_atr", "ret1", "ret5p", "ret20p"]:
            S = F[["ex", var, "day"]].dropna()
            if len(S) < 20: continue
            b, t, n = clustered(S["ex"].values, S[var].values, S["day"])
            res.append({"h": hz, "var": var, "slope": b, "t_day": t, "n": n})
        res.append({"h": hz, "var": "MEAN fa ex (strength)", "slope": out_fa.mean(),
                    "t_day": stats.ttest_1samp(F.dropna(subset=["ex"]).groupby("day")["ex"].sum(), 0).statistic,
                    "n": len(out_fa)})
        res.append({"h": hz, "var": "MEAN fa raw ret", "slope": F[f"f{hz}"].mean(), "t_day": np.nan, "n": F[f"f{hz}"].notna().sum()})
    out["slopes (excess in usual-move units)"] = pd.DataFrame(res)

    G = D[D["pos"] % 5 == 0].copy()
    drift = G.groupby("coin")["f5"].mean(); sd = G.groupby("coin")["f5"].std()
    G["ex"] = (G["f5"] - G["coin"].map(drift)) / G["coin"].map(sd)
    F = G[G["fa"] == 1].dropna(subset=["ex"])
    out["h5 fa by coin"] = F.groupby("coin")["ex"].agg(["mean", "count"])
    out["h5 fa by year"] = F.groupby("year")["ex"].agg(["mean", "count"])
    out["h5 fa by age bin"] = F.groupby(pd.cut(F["age"], [0, 10, 20, 30, 60, 120, 1000]))["ex"].agg(["mean", "count"])
    out["h5 fa by shadow_atr q"] = F.groupby(pd.qcut(F["shadow_atr"], 4, duplicates="drop"))["ex"].agg(["mean", "count"])
    out["h5 fa by ret20p q"] = F.groupby(pd.qcut(F["ret20p"], 4, duplicates="drop"))["ex"].agg(["mean", "count"])
    out["h5 fa by clpos q"] = F.groupby(pd.qcut(F["clpos"], 4, duplicates="drop"))["ex"].agg(["mean", "count"])
    # daily-all-bars shadow, h1/h3 with all fa days
    A = D[D["fa"] == 1].copy()
    A["f3ex"] = A["f3"] - A["coin"].map(D.groupby("coin")["f3"].mean())
    out["all fa days f3 by shadow_atr q (overlap info)"] = A.groupby(pd.qcut(A["shadow_atr"], 5, duplicates="drop"))["f3ex"].agg(["mean", "count"])
    return out

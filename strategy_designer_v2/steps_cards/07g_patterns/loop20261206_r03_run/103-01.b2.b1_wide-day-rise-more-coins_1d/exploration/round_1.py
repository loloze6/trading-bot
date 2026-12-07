import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, h, l, o, v = b["close"], b["high"], b["low"], b["open"], b["volume"]
            rng = (h - l) / c
            pc = c.shift(1)
            r1 = c / pc - 1
            sd20 = r1.rolling(20, min_periods=15).std()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "rr": rng / rng.rolling(20, min_periods=15).mean() - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "z1": r1 / sd20,
                "z5": (c / c.shift(5) - 1) / (sd20 * np.sqrt(5)),
                "z20": (c / c.shift(20) - 1) / (sd20 * np.sqrt(20)),
                "dhi20": c / h.rolling(20, min_periods=15).max() - 1,
                "dlo20": c / l.rolling(20, min_periods=15).min() - 1,
                "volr": np.log(v / v.rolling(20, min_periods=15).mean()),
                "gap": (o / pc - 1) / sd20,
                "vol20": sd20,
                "fc": b["forecast"],
                "pos": b["postRebalance_current_allocation"],
                "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "fwd": c.shift(-H) / c - 1,
            })
            f = f.iloc[::H]
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    A = A[A["fwd"].notna()]
    A["exc"] = A["fwd"] - A.groupby("coin")["fwd"].transform("mean")
    R = A[A["reg"]].copy()
    out = {"n_reg_grid": len(R), "n_reg_days": R["day"].nunique(),
           "reg_mean_exc": R["exc"].mean()}

    def daycl_t(s):
        d = s.groupby(s.index).sum() if False else None
        return None

    def tab(df, col, q=5):
        d = df[df[col].notna()].copy()
        d["bin"] = pd.qcut(d[col], q, labels=False, duplicates="drop")
        res = []
        for k, g in d.groupby("bin"):
            daysum = g.groupby("day")["exc"].mean()
            t = daysum.mean() / (daysum.std(ddof=1) / np.sqrt(len(daysum))) if len(daysum) > 2 else np.nan
            res.append({"bin": k, "lo": g[col].min(), "hi": g[col].max(), "n": len(g),
                        "days": len(daysum), "mean_exc_%": 100 * g["exc"].mean(), "t_day": t})
        rho, p = stats.spearmanr(d[col], d["exc"])
        r = pd.DataFrame(res)
        r["spearman"] = rho
        return r

    for col in ["rr", "clv", "z1", "z5", "z20", "dhi20", "dlo20", "volr", "gap", "vol20"]:
        out["q_" + col] = tab(R, col)
    wdg = R.groupby("wd")["exc"].agg(["count", "mean", "std"])
    wdg["t"] = wdg["mean"] / (wdg["std"] / np.sqrt(wdg["count"]))
    out["weekday"] = wdg
    # interaction wide day x close location
    W = R[R["rr"] > R["rr"].median()]
    out["wide_by_clv"] = tab(W, "clv", 3)
    out["wide_by_z20"] = tab(W, "z20", 3)
    # by window
    out["by_window"] = R.groupby("win")["exc"].agg(["count", "mean"])
    return out

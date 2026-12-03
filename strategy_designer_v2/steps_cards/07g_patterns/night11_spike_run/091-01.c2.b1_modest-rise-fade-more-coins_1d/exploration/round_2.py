import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            sd365 = sd30.rolling(365, min_periods=120).median()
            for h in (3, 5, 10):
                f = c.shift(-h) / c - 1
                rows.append(pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "h": h,
                    "tr30": c / c.shift(30) - 1, "tr60": c / c.shift(60) - 1,
                    "tr30z": (c / c.shift(30) - 1) / (sd30 * np.sqrt(30)),
                    "agit": np.where(sd365.isna(), "na", np.where(sd30 > sd365, "agit", "calm")),
                    "fwd": f, "usual": sd30 * np.sqrt(h),
                    "day": b["timestamp"].astype(str).str[:10],
                    "year": pd.to_datetime(b["timestamp"]).dt.year}))
    A = pd.concat(rows, ignore_index=True)
    A = A[(A["pos"] % A["h"]) == 0].copy()
    drift = A.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    A = A.join(drift, on=["coin", "h"])
    A["ex"] = A["fwd"] - A["drift"]
    A = A.dropna(subset=["ex", "tr30z", "tr60"])
    A["trend"] = np.where(A.tr60 < -0.1, "fall", np.where(A.tr60 > 0.1, "rise", "chop"))

    def stat(g):
        m = g["ex"].mean()
        s = g.groupby("day")["ex"].apply(lambda x: (x - m).sum())
        D = len(s)
        se = np.sqrt((s ** 2).sum() * D / max(D - 1, 1)) / len(g) if D > 1 else np.nan
        rho = stats.spearmanr(g["tr30z"], g["ex"])[0] if len(g) > 10 else np.nan
        return pd.Series({"n": len(g), "days": D, "mean_ex": m, "t": m / se if se else np.nan, "rho_tr30z": rho})

    out = {}
    A["zb"] = pd.qcut(A["tr30z"], 5, labels=False)
    for h in (3, 5, 10):
        out[f"tr30z_quintile_h{h}"] = A[A.h == h].groupby("zb").apply(stat)
    H = A[A.h == 5]
    out["h5_by_trend_agit_q"] = H[H.agit != "na"].groupby(["trend", "agit", "zb"]).apply(stat)
    lo = H[H.zb == 0]
    out["h5_lowest_quintile_by_year"] = lo.groupby("year").apply(stat)
    out["h5_lowest_quintile_by_coin"] = lo.groupby("coin").apply(stat)
    # graded slope: ex/usual on tr30z, per window
    H = H.dropna(subset=["usual"])
    H["exs"] = H["ex"] / H["usual"]
    sl = H.groupby("win").apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g.tr30z, g.exs)[0]}))
    out["h5_rho_by_window"] = sl
    out["h5_rho_positive_windows"] = float((sl["rho"] > 0).mean())
    return out

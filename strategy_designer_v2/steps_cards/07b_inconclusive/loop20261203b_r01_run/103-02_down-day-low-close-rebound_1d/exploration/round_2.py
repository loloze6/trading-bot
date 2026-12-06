import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].astype(float).pct_change().dropna().values)
        mu = np.concatenate(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=15).std().shift(1)
            sd90 = r1.rolling(90, min_periods=30).std().shift(1)
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "w": w, "year": ts.dt.year, "day": ts.dt.floor("D"),
                               "r1": r1, "z30": r1 / sd30, "z90": r1 / sd90,
                               "loc": (h - c) / (h - l).replace(0, np.nan),
                               "tr": b["regime_trend"], "ag": b["regime_agitation"],
                               "f1": c.shift(-1) / c - 1 - mu,
                               "f2": c.shift(-2) / c - 1 - 2 * mu,
                               "f3": c.shift(-3) / c - 1 - 3 * mu})
            # non-overlapping grid flags
            df["g2"] = (np.arange(len(df)) % 2 == 0)
            df["g3"] = (np.arange(len(df)) % 3 == 0)
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    reg = (d.tr == "choppy") & (d.ag == "agitated")

    def clslope(x, y, days):
        X = np.column_stack([np.ones(len(x)), x])
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        sc = pd.DataFrame(X * e[:, None]).groupby(days.values).sum().values
        G = len(sc)
        V = XtXi @ (sc.T @ sc) @ XtXi * G / (G - 1)
        return beta[1], beta[1] / np.sqrt(V[1, 1]), len(x), G

    out = {}
    for name, mask in [("regime", reg), ("outside", ~reg)]:
        dd = d[mask & (d.r1 < 0)].dropna(subset=["f1", "z30", "z90", "loc"])
        res = {}
        for var in ["z30", "z90", "loc"]:
            x = -dd[var].values if var != "loc" else dd[var].values
            res[var] = clslope(x, dd.f1.values, dd.day)
        both = dd
        out[f"slopes_f1_{name}"] = pd.DataFrame(res, index=["slope", "t_day", "n", "days"]).T
    dd = d[reg & (d.r1 < 0)].dropna(subset=["f1", "z90", "loc"]).copy()
    dd["zd"] = pd.qcut(dd["z90"], 6, labels=[f"s{i}" for i in range(1, 7)])
    out["regime_f1_by_z90_sextile"] = dd.groupby("zd").agg(mean=("f1", "mean"), n=("f1", "size"), zmed=("z90", "median"))
    deep = dd[dd.z90 <= dd.z90.quantile(1/3)]
    out["deep_third_by_coin"] = deep.groupby("coin").f1.agg(["mean", "count"])
    out["deep_third_by_year"] = deep.groupby("year").f1.agg(["mean", "count"])
    # non-overlapping 2- and 3-day on grid
    for k in (2, 3):
        s = d[reg & (d.r1 < 0) & d[f"g{k}"]].dropna(subset=[f"f{k}", "z90"])
        out[f"nonoverlap_h{k}_slope_z90"] = pd.Series(clslope(-s.z90.values, s[f"f{k}"].values, s.day), index=["slope", "t_day", "n", "days"])
    # loc on top of z
    X = dd[["z90", "loc"]].copy(); X["z90"] = -X["z90"]
    Xm = np.column_stack([np.ones(len(X)), X.values])
    beta, *_ = np.linalg.lstsq(Xm, dd.f1.values, rcond=None)
    out["joint_beta_negz_loc"] = pd.Series(beta[1:], index=["negz90", "loc"])
    return out

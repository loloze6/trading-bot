import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; n = len(df)
            r1 = pd.Series(c).pct_change().values
            vol30 = pd.Series(r1).rolling(30, min_periods=20).std().values
            for i in range(0, n, 5):
                rec = {"coin": coin, "w": w, "trend": df["regime_trend"].iloc[i], "agit": df["regime_agitation"].iloc[i],
                       "fc": df["forecast"].iloc[i], "z": r1[i] / vol30[i] if vol30[i] and not np.isnan(vol30[i]) else np.nan,
                       "day": str(pd.Timestamp(df["timestamp"].iloc[i]).date())}
                for h in (5, 10):
                    rec[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    for h in (5, 10):
        d[f"x{h}"] = d[f"f{h}"] - d.groupby("coin")[f"f{h}"].transform("mean")
    rc = d[(d.trend == "rising") & (d.agit == "calm")].dropna(subset=["z"])
    def cl(g, y, x):
        g = g.dropna(subset=[y, x])
        X = np.column_stack([np.ones(len(g)), g[x].values]); Y = g[y].values
        b = np.linalg.lstsq(X, Y, rcond=None)[0]; e = Y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        S = np.zeros((2, 2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; S += np.outer(s, s)
        V = XtXi @ S @ XtXi
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "slope": b[1], "t_cl": b[1] / np.sqrt(V[1, 1])})
    out = {}
    up = rc[rc.z > 0]
    out["rises_slope_on_raw_z"] = pd.DataFrame({h: cl(up, f"x{h}", "z") for h in (5, 10)}).T
    out["rises_slope_on_fc"] = pd.DataFrame({h: cl(up[up.fc > 0], f"x{h}", "fc") for h in (5, 10)}).T
    out["all_slope_on_raw_z"] = pd.DataFrame({h: cl(rc, f"x{h}", "z") for h in (5, 10)}).T
    out["corr_fc_z_on_rises"] = float(up[["fc", "z"]].corr().iloc[0, 1])
    out["rises_z_halves"] = up.assign(hi=up.z > up.z.median()).groupby("hi").agg(z=("z", "mean"), n=("x5", "count"), x5=("x5", "mean"), x10=("x10", "mean"))
    return out

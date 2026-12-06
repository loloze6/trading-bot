import numpy as np
import pandas as pd
from scipy import stats

def _ols(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    m = np.isfinite(x) & np.isfinite(y)
    x, y = x[m], y[m]
    n = len(x)
    if n < 5 or np.std(x) == 0:
        return np.nan, np.nan, n
    r = stats.linregress(x, y)
    return r.slope, r.slope / r.stderr if r.stderr > 0 else np.nan, n

def explore(data):
    bars = data["bars"]
    rows = []
    horizons = [1, 3, 5, 10]
    # coin mean h-day return over all windows, non-overlapping grid
    means = {}
    for coin, wins in bars.items():
        for h in horizons:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            means[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            hi = df["high"].rolling(20, min_periods=20).max()
            ret = df["close"].pct_change()
            sd = ret.rolling(20, min_periods=20).std()
            depth = ((df["close"] - hi) / hi / sd).values
            r20 = (df["close"] / df["close"].shift(20) - 1).values
            r5 = (df["close"] / df["close"].shift(5) - 1).values
            inreg = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            fc = df["forecast"].values
            n = len(df)
            for i in range(0, n, 3):
                if not inreg[i] or not (fc[i] > 0):
                    continue
                rec = {"coin": coin, "w": w, "fc": fc[i], "depth": depth[i], "r20": r20[i], "r5": r5[i],
                       "year": pd.Timestamp(df["timestamp"].iloc[i]).year}
                for h in horizons:
                    rec[f"x{h}"] = (c[i + h] / c[i] - 1 - means[(coin, h)]) if i + h < n else np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    out["n_cases"] = len(d)
    # by horizon
    hz = []
    for h in horizons:
        s, t, n = _ols(d["fc"], d[f"x{h}"])
        x = d[f"x{h}"].dropna()
        hz.append({"h": h, "slope": s, "t": t, "n": n, "mean_x": x.mean(), "t_mean": x.mean() / x.std() * np.sqrt(len(x))})
    out["by_horizon_fc"] = pd.DataFrame(hz)
    # depth regressions
    hz2 = []
    for h in horizons:
        s, t, n = _ols(-d["depth"], d[f"x{h}"])
        hz2.append({"h": h, "slope_negdepth": s, "t": t, "n": n})
    out["by_horizon_rawdepth"] = pd.DataFrame(hz2)
    # by coin
    bc = []
    for coin, g in d.groupby("coin"):
        s, t, n = _ols(g["fc"], g["x3"])
        bc.append({"coin": coin, "n": n, "slope": s, "t": t, "mean_x3": g["x3"].mean()})
    out["by_coin"] = pd.DataFrame(bc)
    # by window
    bw = []
    for w, g in d.groupby("w"):
        s, t, n = _ols(g["fc"], g["x3"])
        bw.append({"w": w, "n": n, "slope": s, "t": t, "mean_x3": g["x3"].mean()})
    out["by_window"] = pd.DataFrame(bw).set_index("w")
    # by forecast quintile
    d["fq"] = pd.qcut(d["fc"], 5, labels=False, duplicates="drop")
    out["by_fc_quintile"] = d.groupby("fq").agg(fc=("fc", "mean"), depth=("depth", "mean"), n=("x3", "count"),
                                                x1=("x1", "mean"), x3=("x3", "mean"), x5=("x5", "mean"), x10=("x10", "mean"))
    d["dq"] = pd.qcut(d["depth"], 5, labels=False, duplicates="drop")
    out["by_depth_quintile"] = d.groupby("dq").agg(depth=("depth", "mean"), n=("x3", "count"),
                                                   x1=("x1", "mean"), x3=("x3", "mean"), x5=("x5", "mean"), x10=("x10", "mean"))
    # 20-day return quintile
    d["rq"] = pd.qcut(d["r20"], 5, labels=False, duplicates="drop")
    out["by_r20_quintile"] = d.groupby("rq").agg(r20=("r20", "mean"), n=("x3", "count"),
                                                 x3=("x3", "mean"), x5=("x5", "mean"), x10=("x10", "mean"))
    out["corr_fc_depth"] = float(d[["fc", "depth"]].corr().iloc[0, 1])
    out["by_year"] = d.groupby("year").agg(n=("x3", "count"), x3=("x3", "mean"), fc=("fc", "mean"))
    return out

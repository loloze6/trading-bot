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
    return r.slope, (r.slope / r.stderr if r.stderr > 0 else np.nan), n

def explore(data):
    bars = data["bars"]
    horizons = [3, 5, 10, 15]
    means, sds = {}, {}
    for coin, wins in bars.items():
        for h in horizons:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            means[(coin, h)] = np.mean(rs) if rs else np.nan
            sds[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    out = {}
    summ = []
    tertile_tabs = {}
    win_tabs = {}
    for h in horizons:
        rows = []
        for coin, wins in bars.items():
            for w, df in wins.items():
                df = df.reset_index(drop=True)
                c = df["close"].values
                hi = df["high"].rolling(20, min_periods=20).max()
                sd = df["close"].pct_change().rolling(20, min_periods=20).std()
                depth = ((df["close"] - hi) / hi / sd).values
                inreg = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
                fc = df["forecast"].values
                ts = df["timestamp"].values
                n = len(df)
                for i in range(0, n - h, h):
                    if not inreg[i] or not np.isfinite(depth[i]):
                        continue
                    x = c[i + h] / c[i] - 1 - means[(coin, h)]
                    rows.append({"coin": coin, "w": w, "day": str(pd.Timestamp(ts[i]).date()),
                                 "neg_depth": -depth[i], "fc": fc[i], "x": x,
                                 "strength": x / sds[(coin, h)]})
        d = pd.DataFrame(rows)
        if d.empty:
            continue
        s1, t1, n1 = _ols(d["neg_depth"], d["x"])
        dp = d[d["fc"] > 0]
        s2, t2, n2 = _ols(dp["fc"], dp["x"])
        dd = d.groupby("day")["x"].sum()
        tday = d["x"].mean() / (np.sqrt((dd - dd.size and 0).pow(2).sum()) / len(d)) if len(d) > 1 else np.nan
        # day-clustered t of mean excess
        dev = d["x"] - d["x"].mean()
        dsum = dev.groupby(d["day"]).sum()
        se = np.sqrt((dsum ** 2).sum()) / len(d)
        summ.append({"h": h, "n": len(d), "days": d["day"].nunique(),
                     "slope_negdepth": s1, "t_negdepth": t1,
                     "slope_fc(fc>0)": s2, "t_fc": t2, "n_fc": n2,
                     "mean_x": d["x"].mean(), "t_mean_day": d["x"].mean() / se,
                     "strength": d["strength"].mean()})
        d["tert"] = pd.qcut(d["neg_depth"], 3, labels=["shallow", "mid", "deep"])
        tertile_tabs[f"h{h}_by_depth_tertile"] = d.groupby("tert", observed=True).agg(
            neg_depth=("neg_depth", "mean"), n=("x", "count"), mean_x=("x", "mean"),
            sd_x=("x", "std"), strength=("strength", "mean"))
        if h in (3, 10):
            wt = []
            for w, g in d.groupby("w"):
                s, t, n = _ols(g["neg_depth"], g["x"])
                wt.append({"w": w, "n": n, "slope": s, "t": t, "mean_x": g["x"].mean()})
            win_tabs[f"h{h}_by_window"] = pd.DataFrame(wt).set_index("w")
            ct = []
            for cn, g in d.groupby("coin"):
                s, t, n = _ols(g["neg_depth"], g["x"])
                ct.append({"coin": cn, "n": n, "slope": s, "t": t, "mean_x": g["x"].mean()})
            win_tabs[f"h{h}_by_coin"] = pd.DataFrame(ct).set_index("coin")
    out["summary_by_horizon"] = pd.DataFrame(summ)
    out.update(tertile_tabs)
    out.update(win_tabs)
    return out

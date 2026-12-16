import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    sd = {}
    H = [1, 3, 5, 10]
    for coin, wins in bars.items():
        # drift per horizon: non-overlapping grid across all windows
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            sd[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; v = df["volume"].values
            vm = pd.Series(v).shift(1).rolling(30, min_periods=30).mean().values
            n = len(df)
            for t in range(1, n):
                rc = df["regime_trend"].iat[t] == "rising" and df["regime_agitation"].iat[t] == "calm"
                if not rc or not np.isfinite(vm[t]) or vm[t] <= 0 or v[t] <= 0:
                    continue
                up = c[t] > c[t - 1]
                if not up:
                    continue
                r = {"coin": coin, "win": w, "t": t, "lv": np.log(v[t] / vm[t]),
                     "upsize": c[t] / c[t - 1] - 1, "day": t}
                for h in H:
                    if t + h < n:
                        r[f"f{h}"] = -(c[t + h] / c[t] - 1 - drift[(coin, h)])  # short, drift-adj
                        r[f"raw{h}"] = -(c[t + h] / c[t] - 1)
                    else:
                        r[f"f{h}"] = np.nan; r[f"raw{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    # grid: one per 5-bar cell per window per coin
    d["cell"] = d["t"] // 5
    d["thin"] = d["lv"] < 0
    out = {}
    def summ(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(),
                          "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    gd = d.groupby(["coin", "win", "cell", "thin"]).head(1)
    out["thin vs heavy up days, by horizon (short, drift-adj)"] = pd.concat(
        {f"h{h}": gd.groupby("thin").apply(lambda g: summ(g, f"f{h}")) for h in H}, axis=1)
    thin = gd[gd.thin]
    out["thin up days: raw short return by horizon"] = pd.DataFrame(
        {f"h{h}": summ(thin, f"raw{h}") for h in H})
    out["thin by coin h5"] = thin.groupby("coin").apply(lambda g: summ(g, "f5"))
    out["thin by window h5"] = thin.groupby("win").apply(lambda g: summ(g, "f5"))
    gd2 = gd.copy()
    gd2["lvq"] = pd.qcut(gd2["lv"], 5, labels=False)
    out["all up days by volume quintile h5 (0=lightest)"] = gd2.groupby("lvq").apply(
        lambda g: pd.Series({"lv_mean": g.lv.mean(), **summ(g, "f5").to_dict(),
                             "h10mean%": 100 * g.f10.mean(), "h3mean%": 100 * g.f3.mean()}))
    thin2 = thin.copy()
    thin2["szq"] = pd.qcut(thin2["upsize"], 3, labels=False)
    out["thin by up-day size tercile h5"] = thin2.groupby("szq").apply(
        lambda g: pd.Series({"size%": 100 * g.upsize.mean(), **summ(g, "f5").to_dict()}))
    out["slope f5 on -lv, thin"] = str(stats.linregress(-thin["lv"], thin["f5"].fillna(0)) if len(thin) else "")
    return out

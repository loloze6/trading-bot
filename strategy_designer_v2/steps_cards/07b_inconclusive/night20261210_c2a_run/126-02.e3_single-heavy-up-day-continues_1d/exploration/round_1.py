import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (1,3,5,10)}
        for w, df in wins.items():
            c = df["close"].values
            n = len(c)
            for h in allr:
                idx = np.arange(0, n - h, h)
                allr[h].extend(list(c[idx + h] / c[idx] - 1))
        drift[coin] = {h: (np.mean(v) if len(v) else np.nan, np.std(v, ddof=1) if len(v) > 1 else np.nan) for h, v in allr.items()}
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; v = df["volume"].values
            n = len(c)
            vr = pd.Series(v).shift(1).rolling(30).mean()
            vr = v / vr.values
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            for i in range(n):
                if not rc[i] or not (r1[i] > 0) or np.isnan(vr[i]):
                    continue
                rec = {"coin": coin, "win": w, "year": yr[i], "pos": i, "cell": i // 5, "vr": vr[i], "r1": r1[i]}
                for h in (1, 3, 5, 10):
                    rec[f"f{h}"] = c[i + h] / c[i] - 1 - drift[coin][h][0] if i + h < n else np.nan
                rec["usual5"] = drift[coin][5][1]
                rows.append(rec)
    d = pd.DataFrame(rows)
    d["heavy"] = d["vr"] >= 2
    # first per cell per group
    d = d.sort_values(["coin", "win", "pos"])
    first = d.groupby(["coin", "win", "cell", "heavy"]).head(1)
    out = {}
    def summ(g, col="f5"):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean": x.mean(), "median": x.median(), "share>0": (x > 0).mean(),
                          "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    H = first[first.heavy]; O = first[~first.heavy]
    out["heavy_vs_ordinary_by_horizon"] = pd.DataFrame({f"{k}_{h}": summ(g, f"f{h}") for k, g in (("heavy", H), ("ord", O)) for h in (1, 3, 5, 10)}).T
    out["heavy_by_coin"] = H.groupby("coin").apply(summ).round(4)
    out["heavy_by_year"] = H.groupby("year").apply(summ).round(4)
    out["heavy_by_window"] = H.groupby("win").apply(summ).round(4)
    H = H.copy()
    H["vrq"] = pd.cut(H["vr"], [2, 2.5, 3, 4, 100])
    out["heavy_by_vr"] = H.groupby("vrq").apply(summ).round(4)
    out["heavy_by_r1"] = H.groupby(pd.qcut(H["r1"], 3)).apply(summ).round(4)
    allf = first.copy()
    allf["vrq"] = pd.cut(allf["vr"], [0, 0.8, 1.2, 1.6, 2, 3, 100])
    out["all_up_by_vr"] = allf.groupby("vrq").apply(summ).round(4)
    out["spearman_vr_f5_heavy"] = str(stats.spearmanr(H["vr"], H["f5"], nan_policy="omit"))
    out["top5_contrib"] = float(H["f5"].nlargest(5).sum() / H["f5"].sum())
    out["median_excl_top5"] = float(H["f5"].drop(H["f5"].nlargest(5).index).mean())
    return out

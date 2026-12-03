import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    H = [1, 3, 5, 10]
    # drift per coin per horizon, non-overlapping grid within each window
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r = c.pct_change()
            wk = (c / c.shift(7) - 1) / (r.rolling(30).std() * np.sqrt(7))
            ret30 = c / c.shift(30) - 1
            fc = df["forecast"].values
            inreg = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "calm")).values
            n = len(df)
            for start in range(0, n, 5):
                cell = range(start, min(start + 5, n))
                pick = None
                for t in cell:
                    if inreg[t] and fc[t] < -0 and wk.iloc[t] <= -1:
                        pick = t
                        break
                if pick is None:
                    continue
                t = pick
                row = {"coin": coin, "win": w, "t": t, "wk": wk.iloc[t], "fc": fc[t],
                       "ret30": ret30.iloc[t], "year": pd.Timestamp(df["timestamp"].iloc[t]).year,
                       "day": pd.Timestamp(df["timestamp"].iloc[t]).floor("D")}
                for h in H:
                    if t + h < n:
                        row[f"x{h}"] = -(c.iloc[t + h] / c.iloc[t] - 1 - drift[(coin, h)])
                        row[f"tot{h}"] = -(c.iloc[t + h] / c.iloc[t] - 1)
                    else:
                        row[f"x{h}"] = np.nan
                        row[f"tot{h}"] = np.nan
                rows.append(row)
    d = pd.DataFrame(rows)

    def summ(g, col="x5"):
        v = g[col].dropna()
        if len(v) < 2:
            return pd.Series({"n": len(v), "mean": v.mean(), "t": np.nan})
        dd = g.dropna(subset=[col]).groupby("day")[col].sum()
        nd = len(dd)
        t = v.mean() / (np.sqrt((dd - dd.mean() * 0).pow(2).sum() * 0 + ((g.dropna(subset=[col]).groupby("day")[col].apply(lambda s: (s - v.mean()).sum())) ** 2).sum()) / len(v)) if nd > 1 else np.nan
        return pd.Series({"n": len(v), "days": nd, "mean": v.mean(), "t_cl": t, "hit": (v > 0).mean()})

    out = {}
    out["overall_by_h"] = pd.DataFrame({f"h{h}": summ(d, f"x{h}") for h in H}).T
    out["total_by_h"] = pd.DataFrame({f"h{h}": summ(d, f"tot{h}") for h in H}).T
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_window"] = d.groupby("win").apply(summ)
    out["by_year"] = d.groupby("year").apply(summ)
    d["wkbin"] = pd.cut(d["wk"], [-99, -2.5, -2, -1.5, -1])
    out["by_wk_bin"] = d.groupby("wkbin").apply(summ)
    d["r30bin"] = pd.qcut(d["ret30"], 3, labels=["deep30", "mid30", "mild30"])
    out["by_30d_ret"] = d.groupby("r30bin").apply(summ)
    out["corr_wk_x5"] = float(stats.spearmanr(d["wk"], d["x5"], nan_policy="omit")[0])
    out["corr_wk_x10"] = float(stats.spearmanr(d["wk"], d["x10"], nan_policy="omit")[0])
    out["usual5"] = pd.Series({k[0]: v for k, v in usual.items() if k[1] == 5})
    return out

import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [3, 5, 10, 20]
    rows = []
    # drift per coin per horizon: non-overlapping grid, all windows
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]; rng = (b["high"] - b["low"]) / b["close"]
            vm = v.shift(1).rolling(90, min_periods=20).mean()
            rm = rng.shift(1).rolling(90, min_periods=20).mean()
            day = (v / vm) * (rng / rm)
            clim = day.rolling(20, min_periods=10).max()
            r20 = c / c.shift(20) - 1
            raw = b.get("debug_info.components.weak_no_climax.last_history_value")
            n = len(b)
            for i in range(0, n, 10):  # grid of 10
                if b.loc[i, "regime_trend"] != "falling":
                    continue
                rec = dict(coin=coin, win=w, r20=r20[i], clim=clim[i],
                           agit=b.loc[i, "regime_agitation"], fc=b.loc[i, "forecast"],
                           year=pd.Timestamp(b.loc[i, "timestamp"]).year,
                           day=str(pd.Timestamp(b.loc[i, "timestamp"]).date()))
                for h in H:
                    rec[f"x{h}"] = (c[i + h] / c[i] - 1 - drift[(coin, h)]) if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)
    out = {}
    out["n_cases"] = len(df)
    def summ(g, col="x10"):
        s = g[col].dropna()
        return pd.Series({"n": len(s), "mean%": 100 * s.mean(),
                          "t": s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    d = df.dropna(subset=["r20"]).copy()
    d["r20q"] = pd.qcut(d["r20"], 5, labels=["q1_mostfall", "q2", "q3", "q4", "q5_rise"])
    out["fwd_excess_by_r20_quintile_h10"] = d.groupby("r20q").apply(summ)
    out["fwd_excess_by_r20_quintile_h20"] = d.groupby("r20q").apply(lambda g: summ(g, "x20"))
    out["fwd_excess_by_r20_quintile_h5"] = d.groupby("r20q").apply(lambda g: summ(g, "x5"))
    out["fwd_excess_by_r20_quintile_h3"] = d.groupby("r20q").apply(lambda g: summ(g, "x3"))
    fell = d[d["r20"] < 0].dropna(subset=["clim"]).copy()
    fell["climq"] = pd.qcut(fell["clim"], 3, labels=["small_climax", "mid", "big_climax"])
    out["fell_by_climax_h10"] = fell.groupby("climq").apply(summ)
    out["fell_by_climax_h20"] = fell.groupby("climq").apply(lambda g: summ(g, "x20"))
    fell["deep"] = fell["r20"] < fell["r20"].median()
    out["fell_deep_x_climax_h10"] = fell.groupby(["deep", "climq"]).apply(summ)
    out["fell_by_agitation_h10"] = fell.groupby("agit").apply(summ)
    out["fell_deep_by_agitation_h10"] = fell[fell.deep].groupby("agit").apply(summ)
    out["fell_by_window_h10"] = fell.groupby("win").apply(summ)
    out["fell_by_coin_h10"] = fell.groupby("coin").apply(summ)
    out["fell_by_year_h10"] = fell.groupby("year").apply(summ)
    # rank correlations within falling regime
    for h in H:
        s = d.dropna(subset=[f"x{h}"])
        out[f"spearman_r20_vs_x{h}"] = round(stats.spearmanr(s["r20"], s[f"x{h}"])[0], 4)
        s2 = fell.dropna(subset=[f"x{h}"])
        out[f"spearman_clim_vs_x{h}_fell"] = round(stats.spearmanr(s2["clim"], s2[f"x{h}"])[0], 4)
    return out

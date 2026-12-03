import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    # coin mean h-return over all windows (non-overlapping grid)
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            raw = df.get("debug_info.components.depth_below_high.last_history_value")
            depth_re = (c / c.rolling(30, min_periods=20).max() - 1) * 100
            depth = raw.astype(float).where(raw.notna(), depth_re) if raw is not None else depth_re
            ret5p = c / c.shift(5) - 1
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                sub = pd.DataFrame({
                    "coin": coin, "window": w, "h": h,
                    "year": pd.to_datetime(df["timestamp"].iloc[idx]).dt.year.values,
                    "trend": df["regime_trend"].iloc[idx].values,
                    "agit": df["regime_agitation"].iloc[idx].values,
                    "depth": depth.iloc[idx].values,
                    "past5": ret5p.iloc[idx].values,
                    "fwd": fwd.iloc[idx].values,
                    "ts": df["timestamp"].iloc[idx].values,
                })
                rows.append(sub)
    g = pd.concat(rows).dropna(subset=["fwd"])
    mu = g.groupby(["coin", "h"])["fwd"].mean().rename("mu")
    g = g.join(mu, on=["coin", "h"])
    g["ex"] = g["fwd"] - g["mu"]
    g["day"] = pd.to_datetime(g["ts"]).dt.floor("D")
    cc = g[(g.trend == "choppy") & (g.agit == "calm")].dropna(subset=["depth"])

    def stat(d):
        if len(d) < 8:
            return pd.Series({"n": len(d)})
        r, p = stats.spearmanr(d["depth"], d["ex"])
        q = d["depth"].rank(pct=True)
        deep = d.loc[q <= 1/3, "ex"]; shal = d.loc[q > 2/3, "ex"]
        t = stats.ttest_ind(deep, shal, equal_var=False).statistic
        allt = d["ex"].mean() / (d["ex"].std() / np.sqrt(len(d)))
        return pd.Series({"n": len(d), "spear_depth_ex": r, "deep_ex%": deep.mean()*100,
                          "shal_ex%": shal.mean()*100, "t_deep-shal": t,
                          "all_ex%": d["ex"].mean()*100, "t_all": allt,
                          "all_tot%": d["fwd"].mean()*100})
    out = {}
    out["cc by horizon"] = cc.groupby("h").apply(stat)
    c5 = cc[cc.h == 5]
    out["cc h5 by coin"] = c5.groupby("coin").apply(stat)
    out["cc h5 by year"] = c5.groupby("year").apply(stat)
    out["cc h5 by depth quintile"] = c5.groupby(pd.qcut(c5["depth"], 5, duplicates="drop")).agg(
        n=("ex", "size"), ex_mean=("ex", "mean"), tot=("fwd", "mean"))
    # other regimes, h5
    a5 = g[g.h == 5].dropna(subset=["depth"])
    out["all regimes h5"] = a5.groupby(["trend", "agit"]).apply(stat)
    # past 5-day return in cc
    c5b = c5.dropna(subset=["past5"]).copy()
    c5b["depth"] = c5b["past5"]*100
    out["cc h5 past5 as signal"] = stat(c5b).to_frame("v")
    c10 = cc[cc.h == 10].dropna(subset=["past5"]).copy(); c10["depth"] = c10["past5"]*100
    out["cc h10 past5 as signal"] = stat(c10).to_frame("v")
    return out

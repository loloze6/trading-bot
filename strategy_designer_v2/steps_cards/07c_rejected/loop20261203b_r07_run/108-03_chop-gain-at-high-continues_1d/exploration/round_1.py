import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 10, 20]
    drift = {}
    for coin, wins in bars.items():
        # drift per horizon: mean of non-overlapping returns over all windows
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            g20 = c / c.shift(20) - 1
            hi30 = c.rolling(30).max(); lo30 = c.rolling(30).min()
            pos = (c - lo30) / (hi30 - lo30)
            dist = (hi30 - c) / hi30
            ret5p = c / c.shift(5) - 1
            n = len(df)
            for i in range(0, n, 5):
                r = {"coin": coin, "win": w, "year": pd.to_datetime(df["timestamp"].iloc[i]).year,
                     "trend": df["regime_trend"].iloc[i], "agit": df["regime_agitation"].iloc[i],
                     "g20": g20.iloc[i], "pos": pos.iloc[i], "dist": dist.iloc[i], "r5p": ret5p.iloc[i],
                     "fc": df["forecast"].iloc[i]}
                for h in H:
                    if i + h < n:
                        r[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]
                    else:
                        r[f"x{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    ca = d[(d.trend == "choppy") & (d.agit == "agitated")].copy()
    out = {}
    out["n_ca_grid"] = len(ca)
    def summ(g, col):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    # by g20 quintile
    ca["g20q"] = pd.qcut(ca["g20"], 5, labels=False, duplicates="drop")
    ca["posq"] = pd.qcut(ca["pos"], 5, labels=False, duplicates="drop")
    for h in H:
        out[f"by_g20q_x{h}"] = ca.groupby("g20q").apply(lambda g: summ(g, f"x{h}"))
    for h in [5, 10, 20]:
        out[f"by_posq_x{h}"] = ca.groupby("posq").apply(lambda g: summ(g, f"x{h}"))
    out["spearman_g20_x"] = pd.Series({f"x{h}": stats.spearmanr(ca["g20"], ca[f"x{h}"], nan_policy="omit")[0] for h in H})
    out["spearman_pos_x"] = pd.Series({f"x{h}": stats.spearmanr(ca["pos"], ca[f"x{h}"], nan_policy="omit")[0] for h in H})
    out["spearman_r5p_x"] = pd.Series({f"x{h}": stats.spearmanr(ca["r5p"], ca[f"x{h}"], nan_policy="omit")[0] for h in H})
    strong = ca[(ca.fc > 0)]
    out["fc>0_by_coin_x5"] = strong.groupby("coin").apply(lambda g: summ(g, "x5"))
    out["fc>0_by_year_x5"] = strong.groupby("year").apply(lambda g: summ(g, "x5"))
    out["fc>0_horizons"] = pd.DataFrame({f"x{h}": summ(strong, f"x{h}") for h in H}).T
    out["fc==0_horizons"] = pd.DataFrame({f"x{h}": summ(ca[ca.fc <= 0], f"x{h}") for h in H}).T
    # all regimes, g20 top quintile x5 for context
    d["g20q"] = d.groupby(["trend", "agit"])["g20"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop") if s.notna().sum() > 20 else np.nan)
    out["regime_g20q_x5_t"] = d.groupby(["trend", "agit", "g20q"]).apply(lambda g: summ(g, "x5")["mean%"]).unstack()
    return out

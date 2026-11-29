def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    drift = {}
    for coin, ws in bars.items():
        rs = []
        for w, df in ws.items():
            c = df["close"].values
            for i in range(0, len(c) - 5, 5):
                rs.append(c[i + 5] / c[i] - 1)
        drift[coin] = np.mean(rs)
    cases = []; grid = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; f = df["forecast"].fillna(0).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            reg = df["regime"].values
            n = len(df)
            ref = 0.0; taken = set()
            for i in range(n):
                if f[i] == 0:
                    ref = 0.0; continue
                ref = max(ref, f[i]) if ref != 0 else ref
                if ref - f[i] >= 2:
                    cell = i // 5
                    if cell not in taken and i + 5 < n:
                        taken.add(cell)
                        u = -(c[i + 5] / c[i] - 1 - drift[coin])
                        u10 = -(c[min(i + 10, n - 1)] / c[i] - 1 - 2 * drift[coin]) if i + 10 < n else np.nan
                        u3 = -(c[i + 3] / c[i] - 1 - drift[coin] * 0.6)
                        cases.append(dict(coin=coin, w=w, year=yr[i], fc=f[i], u5=u, u10=u10, u3=u3,
                                          day=str(df["timestamp"].iloc[i])[:10]))
                    ref = f[i]
            for i in range(0, n - 5, 5):
                if reg[i] == "mean_reversion":
                    grid.append(dict(coin=coin, w=w, year=yr[i], fc=f[i],
                                     u5=-(c[i + 5] / c[i] - 1 - drift[coin])))
    d = pd.DataFrame(cases); g = pd.DataFrame(grid)
    def summ(x, col="u5"):
        x = x[col].dropna()
        return pd.Series(dict(n=len(x), mean=x.mean(), median=x.median(), pos_share=(x > 0).mean(),
                              t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan))
    out = {}
    out["cases_all"] = pd.DataFrame({k: summ(d, k) for k in ("u3", "u5", "u10")}).T
    dd = d.groupby("day")["u5"].sum()
    out["cases_day_clustered_t"] = d["u5"].mean() / (np.sqrt((( d.groupby("day")["u5"].apply(lambda s: (s - d["u5"].mean()).sum()))**2).sum()) / len(d))
    out["cases_by_window"] = d.groupby("w").apply(summ)
    out["cases_by_year"] = d.groupby("year").apply(summ)
    out["cases_by_coin"] = d.groupby("coin").apply(summ)
    d["fq"] = pd.qcut(d["fc"].rank(method="first"), 3, labels=["strongest", "mid", "weakest"])
    out["cases_by_forecast_tercile"] = d.groupby("fq").apply(summ)
    out["grid_regime_n"] = len(g)
    g["inbet"] = g["fc"] <= -2
    out["grid_regime_by_inbet"] = g.groupby("inbet").apply(summ)
    out["grid_spearman_fc_u5"] = stats.spearmanr(g["fc"], g["u5"]).correlation
    trim = d["u5"].clip(d["u5"].quantile(0.05), d["u5"].quantile(0.95))
    out["cases_u5_winsor5_mean_t"] = pd.Series(dict(mean=trim.mean(), t=trim.mean() / (trim.std() / np.sqrt(len(trim)))))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        # normal drift per horizon: non-overlapping grid, all windows
        for h in H:
            rr = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(rr), np.std(rr, ddof=1))
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            lr = np.log(c / c.shift(1))
            others = []
            for k in range(1, 12):
                col = f"other_close_{k}"
                if col in df:
                    oc = pd.to_numeric(df[col], errors="coerce")
                    others.append(np.log(oc / oc.shift(1)))
            O = pd.concat(others, axis=1)
            allm = pd.concat([lr, O], axis=1).mean(axis=1)
            othm = O.mean(axis=1)
            nup = (O > 0).sum(axis=1) / O.notna().sum(axis=1)
            lr5 = np.log(c / c.shift(5))
            for i in range(len(df)):
                if not (allm.iloc[i] <= -0.05 and lr.iloc[i] < allm.iloc[i]):
                    continue
                r = {"coin": coin, "win": w, "day": str(df["timestamp"].iloc[i])[:10],
                     "year": str(df["timestamp"].iloc[i])[:4],
                     "ag": df["regime_agitation"].iloc[i], "tr": df["regime_trend"].iloc[i],
                     "mkt": allm.iloc[i], "lag": lr.iloc[i] - othm.iloc[i],
                     "coin5": lr5.iloc[i], "grid3": i % 3 == 0}
                for h in H:
                    if i + h < len(df):
                        m, s = drift[(coin, h)]
                        r[f"x{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - m
                        r[f"s{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - m) / s
                rows.append(r)
    d = pd.DataFrame(rows)

    def ct(sub, col):
        sub = sub.dropna(subset=[col])
        if len(sub) < 3:
            return pd.Series({"n": len(sub), "days": 0, "mean": np.nan, "t": np.nan})
        g = sub.groupby("day")[col].apply(lambda v: (v - sub[col].mean()).sum())
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / max(D - 1, 1)) / len(sub)
        return pd.Series({"n": len(sub), "days": D, "mean": sub[col].mean(), "t": sub[col].mean() / se if se > 0 else np.nan})

    out = {}
    out["by_regime_agit_x3"] = d.groupby("ag").apply(lambda s: ct(s, "x3"))
    a = d[d.ag == "agitated"]
    out["agit_horizons"] = pd.DataFrame({f"x{h}": ct(a, f"x{h}") for h in H}).T
    out["all_horizons"] = pd.DataFrame({f"x{h}": ct(d, f"x{h}") for h in H}).T
    out["agit_by_trend_x3"] = a.groupby("tr").apply(lambda s: ct(s, "x3"))
    out["agit_by_trend_x5"] = a.groupby("tr").apply(lambda s: ct(s, "x5"))
    a = a.copy()
    a["mq"] = pd.qcut(a["mkt"], 3, labels=["deep", "mid", "shallow"])
    a["lq"] = pd.qcut(a["lag"], 3, labels=["biglag", "midlag", "smalllag"])
    out["agit_by_mkt_tercile_x3"] = a.groupby("mq").apply(lambda s: ct(s, "x3"))
    out["agit_by_lag_tercile_x3"] = a.groupby("lq").apply(lambda s: ct(s, "x3"))
    out["agit_by_coin_x3"] = a.groupby("coin").apply(lambda s: ct(s, "x3"))
    out["agit_by_year_x3"] = a.groupby("year").apply(lambda s: ct(s, "x3"))
    out["agit_corr_mkt_x3"] = stats.spearmanr(a["mkt"], a["x3"], nan_policy="omit")[0]
    out["agit_corr_lag_x3"] = stats.spearmanr(a["lag"], a["x3"], nan_policy="omit")[0]
    out["agit_x3_median"] = a["x3"].median()
    out["agit_x3_share_pos"] = (a["x3"] > 0).mean()
    out["agit_s3_mean"] = a["s3"].mean()
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    sd = {}
    for coin, wins in data["bars"].items():
        rets = {h: [] for h in (1, 2, 3, 5, 7)}
        for w, b in wins.items():
            c = b["close"].values
            for h in rets:
                idx = np.arange(0, len(c) - h, h)
                rets[h] += list(c[idx + h] / c[idx] - 1)
        drift[coin] = {h: np.mean(v) for h, v in rets.items()}
        sd[coin] = np.std(rets[3], ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"])
            c = b["close"].values
            vol = b["volume"].values
            col = "debug_info.components.wd_vol.last_history_value"
            for i in np.where(ts.dt.day == 1)[0]:
                r = {"coin": coin, "win": w, "year": ts[i].year, "month": ts[i].month,
                     "wd": ts[i].dayofweek, "date": ts[i].normalize(),
                     "ratio": b[col].iloc[i] if col in b else np.nan,
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i]}
                # own recomputed ratio
                past = [vol[i - 7 * k] for k in range(1, 13) if i - 7 * k >= 0]
                r["ratio2"] = vol[i] / np.mean(past) if len(past) >= 4 else np.nan
                for h in (1, 2, 3, 5, 7):
                    if i + h < len(c):
                        r[f"x{h}"] = c[i + h] / c[i] - 1 - drift[coin][h]
                # day before (last day of month) return and the 1st's own return
                if i >= 1:
                    r["r_day1"] = c[i] / c[i - 1] - 1 - drift[coin][1]
                if i >= 2:
                    r["r_last"] = c[i - 1] / c[i - 2] - 1 - drift[coin][1]
                r["z3"] = r.get("x3", np.nan) / sd[coin]
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}

    def tday(s, dates):
        g = pd.DataFrame({"v": s, "d": dates}).dropna().groupby("d")["v"].sum()
        n = len(g)
        return pd.Series({"mean_per_case": s.mean(), "t_by_day": g.mean() / g.std(ddof=1) * np.sqrt(n) if n > 2 else np.nan, "days": n, "cases": s.notna().sum()})

    out["horizons"] = pd.DataFrame({k: tday(d[k], d["date"]) for k in ["r_last", "r_day1", "x1", "x2", "x3", "x5", "x7"]}).T
    d["q"] = pd.qcut(d["ratio"], 4, labels=["q1", "q2", "q3", "q4"])
    out["x3_by_ratio_quartile"] = d.groupby("q").agg(n=("x3", "count"), x3=("x3", "mean"), x1=("x1", "mean"), x5=("x5", "mean"), ratio=("ratio", "mean"), day1=("r_day1", "mean"))
    out["by_coin"] = d.groupby("coin").agg(n=("x3", "count"), x3=("x3", "mean"), corr=("x3", lambda s: s.corr(d.loc[s.index, "ratio"])))
    out["by_year"] = d.groupby("year").agg(n=("x3", "count"), x3=("x3", "mean"), corr=("x3", lambda s: s.corr(d.loc[s.index, "ratio"])))
    out["by_trend"] = d.groupby("trend").agg(n=("x3", "count"), x3=("x3", "mean"), corr=("x3", lambda s: s.corr(d.loc[s.index, "ratio"])))
    out["by_agit"] = d.groupby("agit").agg(n=("x3", "count"), x3=("x3", "mean"), corr=("x3", lambda s: s.corr(d.loc[s.index, "ratio"])))
    out["by_weekday"] = d.groupby("wd").agg(n=("x3", "count"), x3=("x3", "mean"), ratio=("ratio", "mean"))
    # relation of ratio with the day-1 return itself (is volume just big move?)
    out["corr_ratio_day1ret"] = float(d[["ratio", "r_day1"]].dropna().corr().iloc[0, 1])
    out["corr_ratio_absday1"] = float(pd.concat([d["ratio"], d["r_day1"].abs()], axis=1).dropna().corr().iloc[0, 1])
    # x3 split by day-1 sign
    d["up1"] = np.where(d["r_day1"] > 0, "day1_up", "day1_down")
    out["x3_by_day1_sign_and_ratio_half"] = d.assign(hi=np.where(d["ratio"] > d["ratio"].median(), "hi", "lo")).groupby(["up1", "hi"]).agg(n=("x3", "count"), x3=("x3", "mean"))
    # robustness: rank correlation
    dd = d[["ratio", "x3"]].dropna()
    out["spearman_ratio_x3"] = float(stats.spearmanr(dd["ratio"], dd["x3"])[0])
    out["pearson_ratio_x3"] = float(dd.corr().iloc[0, 1])
    out["ratio_quantiles"] = d["ratio"].describe()
    return out

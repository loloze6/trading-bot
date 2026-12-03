def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 7
    rows = []
    for coin, wins in data["bars"].items():
        # holding mean per horizon across all windows (grid)
        for h in (3, 7, 14):
            pass
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r1 = pd.Series(c).pct_change()
            sd30 = r1.rolling(30).std()
            ret30 = pd.Series(c) / pd.Series(c).shift(30) - 1
            ratio = ret30 / (sd30 * np.sqrt(30))
            for i in range(0, len(b), H):
                d = {"coin": coin, "w": w, "i": i, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "fc": b["forecast"].iloc[i], "trend": b["regime_trend"].iloc[i],
                     "agit": b["regime_agitation"].iloc[i], "ratio": ratio.iloc[i],
                     "ret30": ret30.iloc[i],
                     "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                for h in (3, 7, 14):
                    d[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < len(c) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    # holding means per coin on 7-grid (approx for 3 and 14 too)
    for h in (3, 7, 14):
        m = df.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = -(df[f"f{h}"] - df["coin"].map(m))
    cc = (df["trend"] == "choppy") & (df["agit"] == "calm")
    s = df[df["fc"] < 0].dropna(subset=["x7"]).copy()

    def tday(sub, col):
        g = sub.groupby("day")[col].sum()
        if len(g) < 3: return np.nan
        return g.mean() / (g.std() / np.sqrt(len(g)))

    out = {}
    out["n_short_cases"] = len(s)
    q = s.copy()
    q["fq"] = pd.qcut(q["fc"].abs().rank(method="first"), 4, labels=["q1small", "q2", "q3", "q4large"])
    out["by_forecast_quartile"] = q.groupby("fq").agg(n=("x7", "size"), mean_x7=("x7", "mean"),
                                                      mean_fc=("fc", "mean"), mean_ratio=("ratio", "mean"))
    q["rq"] = pd.qcut(q["ratio"].rank(method="first"), 4, labels=["r1mostneg", "r2", "r3", "r4leastneg"])
    out["by_raw_ratio_quartile"] = q.groupby("rq").agg(n=("x7", "size"), mean_x3=("x3", "mean"),
                                                       mean_x7=("x7", "mean"), mean_x14=("x14", "mean"),
                                                       mean_ratio=("ratio", "mean"), mean_ret30=("ret30", "mean"))
    out["corr_absfc_x7"] = pd.Series({"spearman": stats.spearmanr(s["fc"].abs(), s["x7"]).correlation,
                                      "spearman_ratio": stats.spearmanr(-s["ratio"], s["x7"], nan_policy="omit").correlation})
    out["by_coin"] = s.groupby("coin").agg(n=("x7", "size"), mean_x7=("x7", "mean"))
    out["by_year"] = s.groupby("year").agg(n=("x7", "size"), mean_x7=("x7", "mean"))
    out["by_window"] = s.groupby("w").agg(n=("x7", "size"), mean_x7=("x7", "mean"))
    out["horizons"] = pd.DataFrame({h: {"mean": s[f"x{h}"].mean(), "t_day": tday(s.dropna(subset=[f"x{h}"]), f"x{h}"),
                                        "n": s[f"x{h}"].notna().sum()} for h in (3, 7, 14)}).T
    # all choppy calm grid bars with falling month (ret30<0), regardless forecast
    a = df[cc & (df["ret30"] < 0)].dropna(subset=["x7", "ratio"]).copy()
    a["rq"] = pd.qcut(a["ratio"].rank(method="first"), 4, labels=["r1mostneg", "r2", "r3", "r4leastneg"])
    out["cc_falls_all_by_ratio"] = a.groupby("rq").agg(n=("x7", "size"), mean_x7=("x7", "mean"),
                                                       mean_x14=("x14", "mean"), mean_ratio=("ratio", "mean"))
    b2 = df[cc & (df["ret30"] >= 0)].dropna(subset=["x7"])
    out["cc_rises_short_signed_x7"] = pd.Series({"n": len(b2), "mean": b2["x7"].mean(), "t": tday(b2, "x7")})
    return out

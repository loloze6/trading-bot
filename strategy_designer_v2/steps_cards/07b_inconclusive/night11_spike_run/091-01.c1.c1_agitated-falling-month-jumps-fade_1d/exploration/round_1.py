def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    H = [1, 2, 3, 5, 7]
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs)
            usual[(coin, h)] = np.std(rs, ddof=1)
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            ret1 = df["close"].pct_change()
            sd30 = ret1.rolling(30, min_periods=20).std()
            z = ret1 / sd30
            r30 = df["close"] / df["close"].shift(30) - 1
            n = len(df)
            for t in range(0, n):
                up = ret1.iloc[t] > 0 if not np.isnan(ret1.iloc[t]) else False
                if not up:
                    continue
                rec = {"coin": coin, "w": w, "t": t, "cell": t // 3,
                       "day": str(df["timestamp"].iloc[t])[:10],
                       "year": str(df["timestamp"].iloc[t])[:4],
                       "inreg": df["regime"].iloc[t] == "mean_reversion",
                       "fc": df["forecast"].iloc[t], "z": z.iloc[t], "r30": r30.iloc[t]}
                for h in H:
                    rec[f"x{h}"] = (-(c[t + h] / c[t] - 1 - drift[(coin, h)])) if t + h < n else np.nan
                    rec[f"tot{h}"] = (-(c[t + h] / c[t] - 1)) if t + h < n else np.nan
                rows.append(rec)
    D = pd.DataFrame(rows)
    cases = D[D.inreg & (D.fc < 0)].sort_values("t").groupby(["coin", "w", "cell"]).head(1)
    others = D[(~D.inreg)].groupby(["coin", "w", "cell"]).head(1)
    def dayt(s, col):
        s = s.dropna(subset=[col])
        g = s.groupby("day")[col].sum()
        n = len(s)
        m = s[col].mean()
        # t with day-clustered deviations
        dev = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "days": s["day"].nunique(), "mean%": 100 * m, "t": m / se if se > 0 else np.nan})
    out = {}
    out["by_horizon_cases"] = pd.DataFrame({h: dayt(cases, f"x{h}") for h in H}).T
    out["by_horizon_other_up_days"] = pd.DataFrame({h: dayt(others, f"x{h}") for h in H}).T
    out["by_coin_x3"] = pd.DataFrame({k: dayt(g, "x3") for k, g in cases.groupby("coin")}).T
    out["by_year_x3"] = pd.DataFrame({k: dayt(g, "x3") for k, g in cases.groupby("year")}).T
    cases = cases.copy()
    cases["zq"] = pd.qcut(cases["z"], 4, labels=["q1", "q2", "q3", "q4"])
    out["by_zquartile_x3"] = pd.DataFrame({k: dayt(g, "x3") for k, g in cases.groupby("zq")}).T
    out["by_zquartile_x5"] = pd.DataFrame({k: dayt(g, "x5") for k, g in cases.groupby("zq")}).T
    cases["fq"] = pd.qcut(cases["r30"], 3, labels=["deepfall", "mid", "mildfall"])
    out["by_fall_tercile_x3"] = pd.DataFrame({k: dayt(g, "x3") for k, g in cases.groupby("fq")}).T
    out["by_fall_tercile_x5"] = pd.DataFrame({k: dayt(g, "x5") for k, g in cases.groupby("fq")}).T
    # all up days in falling month regardless of agitation
    allfall = D[(D.r30 < 0)].groupby(["coin", "w", "cell"]).head(1).copy()
    allfall["zq"] = pd.qcut(allfall["z"], 4, labels=["q1", "q2", "q3", "q4"])
    out["fallmonth_any_agitation_zq_x3"] = pd.DataFrame({k: dayt(g, "x3") for k, g in allfall.groupby("zq")}).T
    out["slope_x3_on_z_cases"] = pd.Series(stats.linregress(cases.dropna(subset=["x3", "z"])["z"], cases.dropna(subset=["x3", "z"])["x3"])._asdict())
    return out

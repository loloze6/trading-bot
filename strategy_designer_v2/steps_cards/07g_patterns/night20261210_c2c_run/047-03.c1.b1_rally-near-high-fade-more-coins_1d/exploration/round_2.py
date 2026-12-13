def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r1 = c / c.shift(1) - 1
            up = (r1 > 0).astype(int)
            run = up.groupby((up != up.shift()).cumsum()).cumsum() * up
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "r1": r1, "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1,
                "f5": c.shift(-5) / c - 1,
                "upr": run,
                "r3p": c / c.shift(3) - 1,
                "ma200": c / c.rolling(200, min_periods=150).mean() - 1,
                "vz": v / v.rolling(30, min_periods=15).mean(),
                "clv": (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "uwick": (b["high"] - np.maximum(b["open"], b["close"])) / c,
                "vol20": r1.rolling(20, min_periods=10).std(),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "grid3": (np.arange(len(b)) % 3) == 0,
            })
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    for h in ["f1", "f3", "f5"]:
        A["x" + h[1]] = A[h] - A["coin"].map(A.groupby("coin")[h].mean())
    F = A[A.fa].copy()
    F["z1"] = F["r1"] / F["vol20"]
    F["day"] = F.ts.dt.floor("D")
    def ct(df, y):
        df = df.dropna(subset=[y])
        s = df.groupby("day")[y].sum(); n = len(df)
        if n < 5: return (n, np.nan, np.nan)
        m = df[y].mean()
        dev = df.assign(e=df[y] - m).groupby("day")["e"].sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return (n, m, m / se if se > 0 else np.nan)
    def tab(df, col, y, q=4):
        df = df.dropna(subset=[col, y])
        g = pd.qcut(df[col], q, labels=False, duplicates="drop")
        r = pd.DataFrame([ct(df[g == k], y) for k in sorted(g.unique())], columns=["n", "mean", "t"])
        r["xmean"] = df.groupby(g)[col].mean().values
        return r
    out = {}
    out["fa_all_x1_x3"] = pd.DataFrame([ct(F, "x1"), ct(F[F.grid3], "x3"), ct(F, "x5")], columns=["n","mean","t"], index=["x1","x3grid","x5all"])
    U = F[F.r1 > 0]
    out["up_x1_by_z1"] = tab(U, "z1", "x1")
    out["up_x1_by_vz"] = tab(U, "vz", "x1")
    out["up_x1_by_clv"] = tab(U, "clv", "x1")
    out["up_x1_by_uwick"] = tab(U, "uwick", "x1")
    out["up_x1_by_run"] = U.groupby(U.upr.clip(upper=4)).apply(lambda d: pd.Series(ct(d, "x1"), index=["n","mean","t"]))
    out["all_x3_by_ma200"] = tab(F[F.grid3], "ma200", "x3")
    out["all_x1_by_ma200"] = tab(F, "ma200", "x1")
    out["all_x1_by_r3p"] = tab(F, "r3p", "x1")
    out["all_x1_by_vz"] = tab(F, "vz", "x1")
    out["all_x1_by_hour_weekday"] = F.groupby(F.ts.dt.dayofweek).apply(lambda d: pd.Series(ct(d, "x1"), index=["n","mean","t"]))
    out["x1_by_window"] = F.groupby("win").apply(lambda d: pd.Series(ct(d, "x1"), index=["n","mean","t"]))
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        r3 = []; r1 = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 3, 3)
            r3 += list(c[idx + 3] / c[idx] - 1)
            idx1 = np.arange(0, len(c) - 1)
            r1 += list(c[idx1 + 1] / c[idx1] - 1)
        d3, d1 = np.mean(r3), np.mean(r1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            hi30 = c.rolling(30, min_periods=30).max()
            D = (hi30 / c - 1) * 100
            ret1 = c.pct_change()
            ret5 = c / c.shift(5) - 1
            vol = ret1.rolling(30).std()
            f1 = c.shift(-1) / c - 1
            f3 = c.shift(-3) / c - 1
            f23 = c.shift(-3) / c.shift(-1) - 1
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            ts = pd.to_datetime(b["timestamp"])
            for i in range(len(b)):
                if not fa.iloc[i]:
                    continue
                rows.append(dict(coin=coin, win=w, grid3=(i % 3 == 0), year=ts.iloc[i].year,
                                 day=ts.iloc[i].strftime("%Y%m%d"),
                                 up=ret1.iloc[i] > 0, ret1=ret1.iloc[i],
                                 z1=ret1.iloc[i] / vol.iloc[i] if vol.iloc[i] > 0 else np.nan,
                                 D=D.iloc[i], ret5=ret5.iloc[i],
                                 x1=f1.iloc[i] - d1, x3=f3.iloc[i] - d3, x23=f23.iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["x3", "D", "ret1"])
    out = {}
    def q(s, n):
        return pd.qcut(s.rank(method="first"), n, labels=False)
    def tab(g, key, val=None):
        t = g.groupby(key).agg(n=("x3", "size"), x1=("x1", "mean"), x3=("x3", "mean"), x23=("x23", "mean"))
        t["t_x3"] = g.groupby(key)["x3"].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan)
        t["t_x1"] = g.groupby(key)["x1"].apply(lambda s: s.dropna().mean() / (s.dropna().std() / np.sqrt(s.dropna().size)) if s.dropna().size > 2 else np.nan)
        if val is not None:
            t[val + "_mean"] = g.groupby(key)[val].mean()
        return t
    up = df[df.up & df.grid3].copy()
    dn = df[(~df.up) & df.grid3].copy()
    allg = df[df.grid3].copy()
    out["n_up_grid"] = len(up)
    out["n_down_grid"] = len(dn)
    out["n_days_up"] = up["day"].nunique()
    for name, fn in [
        ("up_by_D_q5 (0=near high)", lambda: (up.assign(k=q(up["D"], 5)), "k", "D")),
        ("up_by_ret1_q5", lambda: (up.assign(k=q(up["ret1"], 5)), "k", "ret1")),
        ("up_by_z1_q5", lambda: (up.assign(k=q(up["z1"].fillna(0), 5)), "k", "z1")),
        ("up_by_ret5_q5", lambda: (up.dropna(subset=["ret5"]).assign(k=q(up.dropna(subset=["ret5"])["ret5"], 5)), "k", "ret5")),
        ("up_by_coin", lambda: (up, "coin", "D")),
        ("up_by_year", lambda: (up, "year", "D")),
        ("all_by_ret1_q10", lambda: (allg.assign(k=q(allg["ret1"], 10)), "k", "ret1")),
    ]:
        try:
            g, k, v = fn(); out[name] = tab(g, k, v)
        except Exception as e:
            out[name] = "err " + str(e)[:80]
    def ct(g, x, y):
        try:
            g = g.dropna(subset=[x, y]); r, p = stats.pearsonr(g[x], g[y]); return f"r={r:.3f} n={len(g)} p={p:.3f}"
        except Exception as e:
            return "err"
    out["corr_up_D_x3"] = ct(up, "D", "x3")
    out["corr_up_D_x1"] = ct(up, "D", "x1")
    out["corr_up_ret1_x1"] = ct(up, "ret1", "x1")
    out["corr_up_ret1_x3"] = ct(up, "ret1", "x3")
    out["corr_up_z1_x1"] = ct(up, "z1", "x1")
    out["corr_all_ret1_x1"] = ct(allg, "ret1", "x1")
    out["corr_all_z1_x1"] = ct(allg, "z1", "x1")
    out["corr_up_ret5_x3"] = ct(up, "ret5", "x3")
    out["corr_up_ret5_x1"] = ct(up, "ret5", "x1")
    # day-clustered slope of x1 on z1 for up days (all bars, not grid, since 1-day horizon)
    upall = df[df.up].dropna(subset=["z1", "x1"])
    try:
        X = upall["z1"].values; y = upall["x1"].values
        Xc = np.column_stack([np.ones_like(X), X]); beta = np.linalg.lstsq(Xc, y, rcond=None)[0]
        e = y - Xc @ beta; inv = np.linalg.inv(Xc.T @ Xc)
        meat = np.zeros((2, 2))
        for _, idx in upall.groupby("day").indices.items():
            s = Xc[idx].T @ e[idx]; meat += np.outer(s, s)
        V = inv @ meat @ inv
        out["up_all_bars_x1_on_z1"] = f"slope={beta[1]:.5f} t={beta[1]/np.sqrt(V[1,1]):.2f} n={len(upall)} days={upall['day'].nunique()}"
    except Exception as ex:
        out["up_all_bars_x1_on_z1"] = "err"
    return out

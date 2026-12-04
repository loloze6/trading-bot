def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for H in [3, 5, 10]:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = b["high"] - b["low"]
            r3 = b["high"].rolling(3).max() - b["low"].rolling(3).min()
            m20 = rng.rolling(20).mean()
            ratio = r3 / m20
            r1 = rng / m20
            c = b["close"].values
            n = len(b)
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            ts = pd.to_datetime(b["timestamp"])
            ret3 = b["close"] / b["close"].shift(3) - 1
            # where the close sits in the 3-day range (0 low, 1 high)
            pos3 = (b["close"] - b["low"].rolling(3).min()) / r3
            for i in range(0, n, 5):
                if not inreg.iloc[i] or np.isnan(ratio.iloc[i]):
                    continue
                d = {"coin": coin, "day": ts.iloc[i].normalize(), "ratio": ratio.iloc[i], "r1": r1.iloc[i],
                     "ret3": ret3.iloc[i], "pos3": pos3.iloc[i]}
                for H in [3, 5, 10]:
                    d[f"x{H}"] = (c[i + H] / c[i] - 1 - drift[(coin, H)]) if i + H < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}

    def ols_cl(s, xs, y):
        s = s.dropna(subset=xs + [y])
        X = np.column_stack([np.ones(len(s))] + [s[x].values for x in xs])
        Y = s[y].values
        XtXi = np.linalg.inv(X.T @ X)
        beta = XtXi @ X.T @ Y
        e = Y - X @ beta
        sc = pd.DataFrame(X * e[:, None]).groupby(s["day"].values).sum().values
        G = len(sc)
        V = XtXi @ (sc.T @ sc) @ XtXi * G / (G - 1)
        return pd.DataFrame({"x": ["const"] + xs, "beta": beta, "t": beta / np.sqrt(np.diag(V)), "n": len(s), "days": G})

    out["partial_x5_ratio_r1"] = ols_cl(df, ["ratio", "r1"], "x5")
    out["partial_x10_ratio_r1"] = ols_cl(df, ["ratio", "r1"], "x10")
    df["sret"] = np.sign(df["ret3"]) * df["ratio"]
    out["x5_on_signed_ratio"] = ols_cl(df, ["sret"], "x5")
    out["x5_on_pos3"] = ols_cl(df, ["pos3"], "x5")
    out["x5_on_ret3"] = ols_cl(df, ["ret3"], "x5")
    up = df[df["ret3"] > 0]; dn = df[df["ret3"] <= 0]
    out["welch_up3_minus_down3_x5"] = "t %.2f, n %d/%d, means %.4f/%.4f" % (
        stats.ttest_ind(up["x5"].dropna(), dn["x5"].dropna(), equal_var=False)[0],
        up["x5"].notna().sum(), dn["x5"].notna().sum(), up["x5"].mean(), dn["x5"].mean())
    up = up.copy(); up["q"] = pd.qcut(up["ratio"], 3, labels=False)
    out["up3_ratio_terciles"] = up.groupby("q").agg(n=("x5", "count"), x5=("x5", "mean"), x10=("x10", "mean"), ratio=("ratio", "mean"))
    dn = dn.copy(); dn["q"] = pd.qcut(dn["ratio"], 3, labels=False)
    out["down3_ratio_terciles"] = dn.groupby("q").agg(n=("x5", "count"), x5=("x5", "mean"), x10=("x10", "mean"), ratio=("ratio", "mean"))
    out["up3_slope"] = ols_cl(up, ["ratio"], "x5")
    return out

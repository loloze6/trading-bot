def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = 14
    rows = []
    for coin, wins in bars.items():
        per = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            per.extend(list(c[idx + H] / c[idx] - 1))
        mu = np.mean(per) if per else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = pd.Series(b["close"].values)
            n = len(c)
            r28 = c.pct_change(28).values
            er = (c.diff(28).abs() / c.diff().abs().rolling(28).sum()).values
            for i in range(0, n - H, H):
                rows.append(dict(coin=coin, w=w, day=str(b["timestamp"].iloc[i])[:10],
                                 f=b["forecast"].iloc[i], ex=c[i + H] / c[i] - 1 - mu,
                                 r28=r28[i], er=er[i], year=str(b["timestamp"].iloc[i])[:4]))
    df = pd.DataFrame(rows).dropna(subset=["r28", "er", "ex"])

    def ols_cl(s, xs, y="ex"):
        X = np.column_stack([np.ones(len(s))] + [s[x].values for x in xs])
        Y = s[y].values
        XtX = np.linalg.inv(X.T @ X)
        b = XtX @ X.T @ Y
        e = Y - X @ b
        sc = pd.DataFrame(X * e[:, None]).groupby(s["day"].values).sum().values
        G = len(sc)
        V = XtX @ (sc.T @ sc) @ XtX * G / (G - 1)
        t = b / np.sqrt(np.diag(V))
        return pd.DataFrame({"coef": b, "t": t}, index=["const"] + xs).assign(n=len(s), days=G)

    df["sr"] = np.sign(df.r28)
    df["dir_er"] = df.sr * df.er
    df["r28c"] = df.r28.clip(-1, 1)
    df["rer"] = df.r28c * df.er
    out = {}
    out["joint_r28_and_signed_er"] = ols_cl(df, ["r28c", "dir_er"])
    out["joint_r28_and_r28xer"] = ols_cl(df, ["r28c", "rer"])
    out["sign_only"] = ols_cl(df, ["sr"])
    out["sign_and_signed_er"] = ols_cl(df, ["sr", "dir_er"])
    # within same-size bins of |r28|: smooth minus jumpy directional excess
    df["dir_ex"] = df.ex * df.sr
    df["absq"] = pd.qcut(df.r28.abs(), 4, labels=False)
    df["er_hi"] = df.groupby("absq")["er"].transform(lambda x: x > x.median())
    g = df.groupby(["absq", "er_hi"])["dir_ex"].agg(["size", "mean", "std"])
    out["dir_ex_by_size_quartile_and_smooth"] = g
    out["dir_ex_by_year"] = df.groupby("year")["dir_ex"].agg(["size", "mean"])
    return out

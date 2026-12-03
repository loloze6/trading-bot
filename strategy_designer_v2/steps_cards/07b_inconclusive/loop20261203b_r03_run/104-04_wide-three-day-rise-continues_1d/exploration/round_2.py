def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            h3 = hi.rolling(3).max(); l3 = lo.rolling(3).min()
            mr = (hi - lo).rolling(20).mean()
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "mult": (h3 - l3) / mr,
                              "loc": (c - l3) / (h3 - l3),
                              "ret3": c / c.shift(3) - 1,
                              "ret3n": (c / c.shift(3) - 1) / (mr / c),
                              "up3": c > c.shift(3),
                              "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                              "fc": b["forecast"].astype(float),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in [3, 5]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in [3, 5]:
        g = D[D["pos"] % h == 0]
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(g.groupby("coin")[f"f{h}"].mean())
    res = []
    for h in [3, 5]:
        g = D[(D["pos"] % h == 0) & D["ra"] & D["up3"]].dropna(subset=[f"x{h}", "mult", "loc", "ret3n"])
        for var in ["mult", "fc", "ret3", "ret3n", "loc"]:
            s = g.dropna(subset=[var])
            sl = stats.linregress(s[var], s[f"x{h}"])
            res.append({"h": h, "var": var, "n": len(s), "slope_t": sl.slope / sl.stderr,
                        "corr": s[[var, f"x{h}"]].corr().iloc[0, 1]})
        # half split by mult
        med = g["mult"].median()
        for lab, s in [("mult>=med", g[g["mult"] >= med]), ("mult<med", g[g["mult"] < med])]:
            dd = s.groupby("day")[f"x{h}"].sum()
            res.append({"h": h, "var": lab, "n": len(s), "slope_t": np.nan,
                        "corr": s[f"x{h}"].mean(),
                        "t_mean_daycl": dd.mean() / (dd.std() / np.sqrt(len(dd))) * 1.0})
    out["slopes on up3 ra grid (corr col = mean x for halves)"] = pd.DataFrame(res)
    g = D[(D["pos"] % 5 == 0) & D["ra"] & D["up3"]].dropna(subset=["x5", "mult", "ret3n"])
    X = np.column_stack([np.ones(len(g)), (g["mult"] - g["mult"].mean()) / g["mult"].std(),
                         (g["ret3n"] - g["ret3n"].mean()) / g["ret3n"].std()])
    beta, *_ = np.linalg.lstsq(X, g["x5"].values, rcond=None)
    resid = g["x5"].values - X @ beta
    s2 = resid.var(ddof=3); cov = s2 * np.linalg.inv(X.T @ X)
    out["multireg x5 ~ mult + ret3n (std)"] = pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(cov))}, index=["const", "mult", "ret3n"])
    # forecast positive cases vs mult quartile mean x5 and cases count
    q = pd.qcut(g["ret3n"], 3, labels=False)
    out["x5 by ret3n tercile"] = g.groupby(q).agg(n=("x5", "size"), mean_x5=("x5", "mean"), mean_mult=("mult", "mean"), mean_ret3n=("ret3n", "mean"))
    return out

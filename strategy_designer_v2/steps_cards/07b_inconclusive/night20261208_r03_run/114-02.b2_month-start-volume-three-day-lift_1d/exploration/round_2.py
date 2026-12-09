def explore(data):
    import numpy as np, pandas as pd
    rows = []
    col = "debug_info.components.wd_vol.last_history_value"
    for coin, wins in data["bars"].items():
        rets = {h: [] for h in (3, 5)}
        for w, b in wins.items():
            c = b["close"].values
            for h in rets:
                idx = np.arange(0, len(c) - h, h)
                rets[h] += list(c[idx + h] / c[idx] - 1)
        drift = {h: np.mean(v) for h, v in rets.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"])
            c = b["close"].values
            for i in np.where(ts.dt.day == 1)[0]:
                r = {"coin": coin, "date": ts[i].normalize(), "ratio": b[col].iloc[i] if col in b else np.nan}
                for h in (3, 5):
                    if i + h < len(c):
                        r[f"x{h}"] = c[i + h] / c[i] - 1 - drift[h]
                if i >= 1:
                    r["d1"] = c[i] / c[i - 1] - 1
                rows.append(r)
    d = pd.DataFrame(rows).dropna(subset=["ratio"])
    d["lr"] = np.log(d["ratio"])
    d["rk"] = d.groupby("date")["ratio"].rank(pct=True)

    def clus(y, x, dates):
        m = pd.DataFrame({"y": y, "x": x, "d": dates}).dropna()
        X = np.column_stack([np.ones(len(m)), m["x"].values])
        beta = np.linalg.lstsq(X, m["y"].values, rcond=None)[0]
        e = m["y"].values - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in m.groupby("d").indices.items():
            s = X[idx].T @ e[idx]
            meat += np.outer(s, s)
        G = m["d"].nunique(); n = len(m)
        V = XtXi @ meat @ XtXi * G / (G - 1) * (n - 1) / (n - 2)
        return pd.Series({"slope": beta[1], "t": beta[1] / np.sqrt(V[1, 1]), "cases": n, "dates": G})
    out = {}
    top = d["ratio"].quantile(0.95)
    out["slopes"] = pd.DataFrame({
        "x3_ratio": clus(d["x3"], d["ratio"], d["date"]),
        "x3_ratio_no_top5pct": clus(d.loc[d.ratio < top, "x3"], d.loc[d.ratio < top, "ratio"], d.loc[d.ratio < top, "date"]),
        "x3_logratio": clus(d["x3"], d["lr"], d["date"]),
        "x5_ratio": clus(d["x5"], d["ratio"], d["date"]),
        "x5_logratio": clus(d["x5"], d["lr"], d["date"]),
        "x3_logratio_d1down": clus(d.loc[d.d1 < 0, "x3"], d.loc[d.d1 < 0, "lr"], d.loc[d.d1 < 0, "date"]),
        "x3_logratio_d1up": clus(d.loc[d.d1 > 0, "x3"], d.loc[d.d1 > 0, "lr"], d.loc[d.d1 > 0, "date"]),
    }).T
    out["coin_cases"] = d.groupby("coin")["x3"].count()
    return out

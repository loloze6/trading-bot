def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); o = b["open"].astype(float)
            hi = b["high"].astype(float); lo = b["low"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd
            rng = (hi - lo).replace(0, np.nan)
            wick = (hi - c) / rng
            h30 = hi.rolling(30, min_periods=20).max(); l30 = lo.rolling(30, min_periods=20).min()
            reach = (c - l30) / (h30 - l30).replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "z": z, "wick": wick,
                              "reach": reach, "regime": b["regime"].astype(str), "wd": ts.dt.weekday,
                              "year": ts.dt.year, "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1,
                              "f13": c.shift(-4) / c.shift(-1) - 1})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["falling"] = D["regime"] != "chop"
    out = {}
    def unusual(df, col, h):
        g = D[D["pos"] % h == 0]
        dr = g.groupby("coin")[col].mean()
        return df[col] - df["coin"].map(dr)
    def summ(x):
        x = x.dropna()
        n = len(x)
        return pd.Series({"n": n, "mean": x.mean(), "t": x.mean() / (x.std() / np.sqrt(n)) if n > 2 else np.nan})
    F = D[D["falling"] & (D["pos"] % 3 == 0)].copy()
    F["u3"] = unusual(F, "f3", 3); F["u13"] = unusual(F, "f13", 3)
    U = F[F["z"] > 0.5].copy()
    U["wickbin"] = pd.cut(U["wick"], [-0.01, 0.2, 0.4, 0.6, 1.01])
    out["falling up z>0.5: u3 by upper wick"] = U.groupby("wickbin")["u3"].apply(summ).unstack().round(4)
    U["reachbin"] = pd.cut(U["reach"], [-0.01, 0.25, 0.5, 0.75, 1.01])
    out["falling up z>0.5: u3 by reach in 30d range"] = U.groupby("reachbin")["u3"].apply(summ).unstack().round(4)
    out["falling up z>0.5: u13 by reach"] = U.groupby("reachbin")["u13"].apply(summ).unstack().round(4)
    out["corr z vs u3 falling up"] = U[["z", "u3", "u13", "reach", "wick"]].corr().round(3)
    # down days in falling, graded
    Dn = F[F["z"] < 0].copy()
    Dn["zb"] = pd.qcut(Dn["z"], 4)
    out["falling down days: u3 by z quartile"] = Dn.groupby("zb")["u3"].apply(summ).unstack().round(4)
    # Saturday effect consistency by year (falling, fwd1)
    G = D[D["falling"]].copy(); G["u1"] = unusual(G, "f1", 1)
    sat = G[G["wd"] == 5]
    out["falling saturday->sunday u1 by year"] = sat.groupby("year")["u1"].apply(summ).unstack().round(4)
    Ga = D.copy(); Ga["u1"] = unusual(Ga, "f1", 1)
    out["all saturday u1 by year"] = Ga[Ga["wd"] == 5].groupby("year")["u1"].apply(summ).unstack().round(4)
    # trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()], ignore_index=True)
    T["f"] = T["entry_forecast"].abs()
    T["fb"] = pd.qcut(T["f"], 3, duplicates="drop")
    out["trades net pnl by entry forecast"] = T.groupby("fb")["net_profit_loss_percent"].agg(["count", "mean"]).round(3)
    return out

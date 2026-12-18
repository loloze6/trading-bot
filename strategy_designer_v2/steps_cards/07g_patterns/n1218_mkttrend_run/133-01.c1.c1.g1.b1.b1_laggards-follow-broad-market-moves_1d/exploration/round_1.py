import numpy as np
import pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            closes = [b["close"].astype(float)]
            for k in range(1, 12):
                c = f"other_close_{k}"
                if c in b.columns:
                    closes.append(pd.to_numeric(b[c], errors="coerce"))
            C = pd.concat(closes, axis=1)
            r3 = C / C.shift(3) - 1
            f3 = C.shift(-3) / C - 1
            r1 = C / C.shift(1) - 1
            mkt3 = r3.mean(axis=1)
            mktf = f3.iloc[:, 1:].mean(axis=1)
            breadth = (np.sign(r3.sub(0)).mul(np.sign(mkt3), axis=0) > 0).sum(axis=1) / r3.notna().sum(axis=1)
            usual = mkt3.abs().rolling(60, min_periods=20).mean()
            cvol = r1.iloc[:, 0].rolling(20, min_periods=10).std()
            cvol_med = cvol.rolling(365, min_periods=60).median()
            df = pd.DataFrame({
                "coin": coin, "w": w, "ts": b["timestamp"],
                "coin3": r3.iloc[:, 0], "mkt3": mkt3, "fwd": f3.iloc[:, 0],
                "mktf": mktf, "breadth": breadth, "z": mkt3 / usual,
                "c1": r1.iloc[:, 0], "volrel": cvol / cvol_med,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"],
            })
            df = df.iloc[::3]
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["coin3", "mkt3", "fwd"])
    drift = D.groupby("coin")["fwd"].mean()
    D["un"] = D["fwd"] - D["coin"].map(drift)
    D["gap"] = D["coin3"] - D["mkt3"]
    D["dir"] = np.sign(D["mkt3"])
    D["lag"] = (D["gap"] * D["dir"] < 0)
    D["sun"] = D["un"] * D["dir"]
    D["rel"] = (D["fwd"] - D["mktf"])
    D["regime"] = D["trend"].astype(str) + " " + D["agit"].astype(str)
    D["wd"] = pd.to_datetime(D["ts"]).dt.dayofweek

    def tday(g, col):
        g = g.dropna(subset=[col])
        n = len(g)
        if n < 5:
            return pd.Series({"n": n, "days": g["ts"].nunique(), "mean%": np.nan, "t": np.nan})
        m = g[col].mean()
        S = g.groupby("ts")[col].agg(["sum", "count"])
        se = np.sqrt(((S["sum"] - S["count"] * m) ** 2).sum())
        return pd.Series({"n": n, "days": len(S), "mean%": 100 * m, "t": n * m / se if se > 0 else np.nan})

    out = {}
    L = D[D["lag"]]
    out["laggards signed unusual by trend"] = L.groupby("trend").apply(lambda g: tday(g, "sun"))
    out["laggards signed unusual by regime"] = L.groupby("regime").apply(lambda g: tday(g, "sun"))
    out["laggards by mkt dir x trend"] = L.groupby(["trend", "dir"]).apply(lambda g: tday(g, "sun"))
    L2 = L.copy()
    L2["zq"] = pd.qcut(L2["z"].abs(), 5, labels=False, duplicates="drop")
    out["laggards by |z| quintile"] = L2.groupby("zq").apply(lambda g: tday(g, "sun"))
    L2["gq"] = pd.qcut(L2["gap"].abs(), 5, labels=False, duplicates="drop")
    out["laggards by |gap| quintile"] = L2.groupby("gq").apply(lambda g: tday(g, "sun"))
    # relative reversal: coin fwd minus market fwd against gap, all coins
    D2 = D.dropna(subset=["rel"]).copy()
    D2["gq"] = pd.qcut(D2["gap"], 5, labels=False, duplicates="drop")
    out["rel fwd by gap quintile (all)"] = D2.groupby("gq").apply(lambda g: tday(g, "rel"))
    out["rel fwd by gap quintile x trend"] = D2.groupby(["trend", "gq"]).apply(lambda g: tday(g, "rel")).unstack(0).loc[:, ["mean%", "t"]]
    # coin's own 3-day move continuation by regime (unusual signed by own move)
    D["sown"] = D["un"] * np.sign(D["coin3"])
    D3 = D.copy()
    D3["cq"] = D3.groupby("regime")["coin3"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["unusual fwd by own 3d quintile x regime"] = D3.groupby(["regime", "cq"]).apply(lambda g: tday(g, "un")).unstack(1)["t"]
    # market move z quintile -> coin unusual (all coins, not just laggards)
    D4 = D.dropna(subset=["z"]).copy()
    D4["zq"] = pd.qcut(D4["z"], 5, labels=False, duplicates="drop")
    out["unusual fwd by market z quintile x trend"] = D4.groupby(["trend", "zq"]).apply(lambda g: tday(g, "un")).unstack(0).loc[:, ["mean%", "t"]]
    D4["bq"] = pd.cut(D4["breadth"], [0, 0.6, 0.8, 0.95, 1.01])
    out["laggards sun by breadth"] = D4[D4["lag"]].groupby("bq").apply(lambda g: tday(g, "sun"))
    out["unusual by weekday"] = D.groupby("wd").apply(lambda g: tday(g, "un"))
    # book
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bk.append(d.assign(coin=coin, w=w))
    B = pd.concat(bk)
    B["wd"] = pd.to_datetime(B["day"]).dt.dayofweek
    bd = B.groupby("day").agg(book=("book_return", "mean"), hold=("coin_return", "mean"))
    out["book daily mean/std bps"] = pd.Series({"mean": 1e4 * bd["book"].mean(), "std": 1e4 * bd["book"].std(), "hold_mean": 1e4 * bd["hold"].mean(), "corr": bd["book"].corr(bd["hold"])})
    return out

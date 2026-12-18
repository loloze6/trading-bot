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
            mkt3 = r3.mean(axis=1)
            mktf = f3.mean(axis=1)
            usual = mkt3.abs().rolling(60, min_periods=20).mean()
            cusual = r3.iloc[:, 0].abs().rolling(60, min_periods=20).mean()
            breadth = (np.sign(r3).mul(np.sign(mkt3), axis=0) > 0).sum(axis=1) / r3.notna().sum(axis=1)
            df = pd.DataFrame({
                "coin": coin, "w": w, "ts": b["timestamp"],
                "coin3": r3.iloc[:, 0], "mkt3": mkt3, "fwd": f3.iloc[:, 0], "mktf": mktf,
                "z": mkt3 / usual, "cz": r3.iloc[:, 0] / cusual, "breadth": breadth,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            rows.append(df.iloc[::3])
    D = pd.concat(rows, ignore_index=True).dropna(subset=["coin3", "mkt3", "fwd", "z"])
    drift = D.groupby("coin")["fwd"].mean()
    D["un"] = D["fwd"] - D["coin"].map(drift)
    D["dir"] = np.sign(D["mkt3"])
    D["sun"] = D["un"] * D["dir"]
    D["year"] = pd.to_datetime(D["ts"]).dt.year
    D["regime"] = D["trend"].astype(str) + " " + D["agit"].astype(str)
    D["lag"] = (D["coin3"] - D["mkt3"]) * D["dir"] < 0

    def tday(g, col):
        g = g.dropna(subset=[col]); n = len(g)
        if n < 5:
            return pd.Series({"n": n, "days": np.nan, "mean%": np.nan, "t": np.nan})
        m = g[col].mean()
        S = g.groupby("ts")[col].agg(["sum", "count"])
        se = np.sqrt(((S["sum"] - S["count"] * m) ** 2).sum())
        return pd.Series({"n": n, "days": len(S), "mean%": 100 * m, "t": n * m / se if se > 0 else np.nan})

    def slope_t(g, x, y):
        g = g.dropna(subset=[x, y])
        sl, ic, r, p, se = __import__("scipy").stats.linregress(g[x], g[y])
        return pd.Series({"n": len(g), "slope_bps_per_unit": 1e4 * sl, "t_naive": sl / se})

    out = {}
    R = D[D["trend"] == "rising"].copy()
    R["zb"] = pd.cut(R["z"], [-99, -1.5, -0.75, 0, 0.75, 1.5, 2.5, 99])
    out["rising: unusual fwd by market z bin (all coins)"] = R.groupby("zb").apply(lambda g: tday(g, "un"))
    out["rising: signed unusual vs |z| (all coins)"] = slope_t(R.assign(az=R["z"].abs()), "az", "sun")
    out["rising: signed unusual vs signed z"] = slope_t(R, "z", "un")
    out["rising: z>1 unusual by year"] = R[R["z"] > 1].groupby("year").apply(lambda g: tday(g, "un"))
    out["rising: z>1 unusual by agitation"] = R[R["z"] > 1].groupby("agit").apply(lambda g: tday(g, "un"))
    out["rising: z>1 laggard vs leader"] = R[R["z"] > 1].groupby("lag").apply(lambda g: tday(g, "un"))
    out["rising: z>1 by breadth"] = R[R["z"] > 1].groupby(pd.cut(R["breadth"], [0, 0.7, 0.9, 1.01])).apply(lambda g: tday(g, "un"))
    # coin's own scaled 3d move in rising
    R["czb"] = pd.cut(R["cz"], [-99, -1.5, -0.5, 0.5, 1.5, 2.5, 99])
    out["rising: unusual fwd by own cz bin"] = R.groupby("czb").apply(lambda g: tday(g, "un"))
    # all trends, z bins
    D["zb"] = pd.cut(D["z"], [-99, -1.5, 0, 1.5, 99])
    out["all trends: unusual by z bin x trend (t)"] = D.groupby(["trend", "zb"]).apply(lambda g: tday(g, "un"))[["n", "mean%", "t"]].unstack(1)
    F = D[D["regime"] == "falling calm"]
    out["falling calm laggards by year"] = F[F["lag"]].groupby("year").apply(lambda g: tday(g, "sun"))
    out["falling calm: lag vs not, sun"] = F.groupby("lag").apply(lambda g: tday(g, "sun"))
    return out

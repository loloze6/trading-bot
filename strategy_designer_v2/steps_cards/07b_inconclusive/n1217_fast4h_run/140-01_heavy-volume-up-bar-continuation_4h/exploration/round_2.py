import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [6, 18]
    rows = []
    drift = {}; usual = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs); usual[(coin, h)] = np.std(rs, ddof=1)
        # usual 1-bar move
        r1 = []
        for w, df in wins.items():
            c = df["close"].values
            r1.extend(list(c[1:] / c[:-1] - 1))
        sd1 = np.std(r1, ddof=1)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values.astype(float); v = df["volume"].values.astype(float)
            n = len(c)
            ret1 = np.full(n, np.nan); ret1[1:] = c[1:] / c[:-1] - 1
            vm = pd.Series(v).shift(1).rolling(30, min_periods=30).mean().values
            vr = v / vm
            sig = (ret1 > 0) & (vr >= 1.5)
            cell = np.arange(n) // 6
            seen = set()
            ts = pd.to_datetime(df["timestamp"])
            for i in np.where(sig)[0]:
                if cell[i] in seen: continue
                seen.add(cell[i])
                r = {"coin": coin, "day": ts.iloc[i].normalize(), "lvr": np.log(vr[i]),
                     "zr": ret1[i] / sd1, "trend": df["regime_trend"].iloc[i]}
                for h in H:
                    if i + h < n:
                        r[f"x{h}"] = c[i + h] / c[i] - 1 - drift[(coin, h)]
                        r[f"s{h}"] = r[f"x{h}"] / usual[(coin, h)]
                    else:
                        r[f"x{h}"] = np.nan; r[f"s{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)

    def ct(g, col):
        g = g.dropna(subset=[col]); N = len(g)
        if N < 10: return pd.Series({"n": N, "days": np.nan, "mean%": np.nan, "t": np.nan})
        m = g[col].mean()
        S = (g[col] - m).groupby(g["day"]).sum(); D = len(S)
        se = np.sqrt(D / max(D - 1, 1) * (S ** 2).sum()) / N
        return pd.Series({"n": N, "days": D, "mean%": 100 * m, "t": m / se})

    def cslope(g, x, y):
        g = g.dropna(subset=[x, y])
        X = np.column_stack([np.ones(len(g)), g[x].values]); Y = g[y].values
        b = np.linalg.lstsq(X, Y, rcond=None)[0]
        e = Y - X @ b
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T @ e[idx]; meat += np.outer(s, s)
        V = XtXi @ meat @ XtXi
        return f"slope {b[1]:.5f} clustered t {b[1]/np.sqrt(V[1,1]):.2f} n {len(g)}"

    out = {}
    out["slope s6 on lvr clustered"] = cslope(d, "lvr", "s6")
    out["slope s6 on zr clustered"] = cslope(d, "zr", "s6")
    d["lz"] = d["lvr"] * d["zr"]
    out["slope s6 on lvr*zr clustered"] = cslope(d, "lz", "s6")
    out["slope s18 on zr clustered"] = cslope(d, "zr", "s18")
    d["zq"] = pd.qcut(d["zr"], 5, labels=False)
    out["by bar-move(z) quintile s6 (as % usual)"] = d.groupby("zq").apply(lambda g: ct(g, "s6"))
    out["by bar-move(z) quintile x18"] = d.groupby("zq").apply(lambda g: ct(g, "x18"))
    out["zr quintile mean"] = d.groupby("zq")["zr"].mean()
    d["vq"] = pd.qcut(d["lvr"], 3, labels=False)
    d["zq3"] = pd.qcut(d["zr"], 3, labels=False)
    out["vol tercile x bar-move tercile x6"] = d.groupby(["vq", "zq3"]).apply(lambda g: ct(g, "x6"))
    out["rising: by bar-move tercile x6"] = d[d.trend == "rising"].groupby("zq3").apply(lambda g: ct(g, "x6"))
    out["s6 by coin, top bar-move tercile"] = d[d.zq3 == 2].groupby("coin").apply(lambda g: ct(g, "s6"))
    out["corr lvr zr"] = float(d[["lvr", "zr"]].corr().iloc[0, 1])
    return out

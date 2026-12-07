import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    # coin mean returns over all windows for horizons
    H = [1, 3, 5, 10]
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float); h = df["high"].astype(float); l = df["low"].astype(float)
            hi3 = h.rolling(3).max(); lo3 = l.rolling(3).min()
            pos = 2*(c-lo3)/(hi3-lo3) - 1
            r1 = c.pct_change()
            sw = r1.rolling(20).std()
            width = (hi3-lo3)/c / sw
            ret3p = c/c.shift(3) - 1
            d = pd.DataFrame({"coin": coin, "win": w, "i": np.arange(len(df)),
                              "pos": pos, "width": width, "past3": ret3p/ (sw*np.sqrt(3)),
                              "inreg": (df["regime_trend"]=="rising") & (df["regime_agitation"]=="agitated"),
                              "year": pd.to_datetime(df["timestamp"]).dt.year})
            for k in H:
                d[f"f{k}"] = c.shift(-k)/c - 1
            d["day"] = pd.to_datetime(df["timestamp"]).dt.floor("D")
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    for k in H:
        A[f"x{k}"] = A[f"f{k}"] - A.groupby("coin")[f"f{k}"].transform(lambda s: s.iloc[::1].mean())
    def grid(k):
        return A[(A["i"] % k == 0) & A["inreg"]].dropna(subset=["pos", f"x{k}", "width"])
    def clt(g, col, xcol):
        X = g[xcol] - g[xcol].mean(); y = g[col]
        b = (X*(y-y.mean())).sum()/(X**2).sum()
        e = (y-y.mean()) - b*X
        sc = (X*e).groupby(g["day"]).sum()
        se = np.sqrt((sc**2).sum())/(X**2).sum()
        return b, b/se, len(g), g["day"].nunique()
    res = []
    for k in H:
        g = grid(k)
        for xc in ["pos", "width", "past3"]:
            b, t, n, nd = clt(g, f"x{k}", xc)
            res.append({"h": k, "x": xc, "slope": b, "t": t, "n": n, "days": nd})
    out["slopes by horizon"] = pd.DataFrame(res)
    g = grid(3)
    g["pq"] = pd.qcut(g["pos"], 5, labels=False, duplicates="drop")
    g["wq"] = pd.qcut(g["width"], 5, labels=False)
    out["x3 by pos quintile"] = g.groupby("pq")["x3"].agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    out["x3 by width quintile"] = g.groupby("wq")["x3"].agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    out["x3 pos x width"] = g.pivot_table(index="wq", columns=pd.qcut(g["pos"], 3, labels=False), values="x3", aggfunc="mean")
    g5 = grid(5); g5["pq"] = pd.qcut(g5["pos"], 5, labels=False)
    out["x5 by pos quintile"] = g5.groupby("pq")["x5"].agg(["mean", "count"])
    g10 = grid(10); g10["pq"] = pd.qcut(g10["pos"], 3, labels=False); g10["wq"] = pd.qcut(g10["width"], 3, labels=False)
    out["x10 by pos tercile"] = g10.groupby("pq")["x10"].agg(["mean", "count"])
    out["x10 by width tercile"] = g10.groupby("wq")["x10"].agg(["mean", "count"])
    pc = []
    for coin, gg in g.groupby("coin"):
        if len(gg) > 15:
            r = stats.spearmanr(gg["pos"], gg["x3"]); r2 = stats.spearmanr(gg["width"], gg["x3"])
            pc.append({"coin": coin, "n": len(gg), "rho_pos": r[0], "rho_width": r2[0], "mean_x3": gg["x3"].mean()})
    out["by coin"] = pd.DataFrame(pc)
    py = []
    for y, gg in g.groupby("year"):
        if len(gg) > 15:
            py.append({"year": y, "n": len(gg), "rho_pos": stats.spearmanr(gg["pos"], gg["x3"])[0],
                       "rho_width": stats.spearmanr(gg["width"], gg["x3"])[0], "mean_x3": gg["x3"].mean()})
    out["by year"] = pd.DataFrame(py)
    out["drift per coin 3d"] = A[A["i"] % 3 == 0].groupby("coin")["f3"].mean()
    out["inreg mean x3 all"] = g["x3"].mean()
    return out

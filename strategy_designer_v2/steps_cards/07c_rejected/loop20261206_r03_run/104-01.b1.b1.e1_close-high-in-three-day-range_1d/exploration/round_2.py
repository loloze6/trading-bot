import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float); h = df["high"].astype(float); l = df["low"].astype(float)
            r1 = c.pct_change(); sw = r1.rolling(20).std()
            d = pd.DataFrame({"coin": coin, "win": w, "i": np.arange(len(df)),
                              "inreg": (df["regime_trend"]=="rising") & (df["regime_agitation"]=="agitated"),
                              "day": pd.to_datetime(df["timestamp"]).dt.floor("D"),
                              "year": pd.to_datetime(df["timestamp"]).dt.year})
            for L in [3, 5, 10, 20]:
                hi = h.rolling(L).max(); lo = l.rolling(L).min()
                d[f"pos{L}"] = 2*(c-lo)/(hi-lo) - 1
                d[f"wid{L}"] = (hi-lo)/c/(sw*np.sqrt(L))
            for k in [3, 5, 10]:
                d[f"f{k}"] = c.shift(-k)/c - 1
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    for k in [3, 5, 10]:
        A[f"x{k}"] = A[f"f{k}"] - A[A["i"] % k == 0].groupby("coin")[f"f{k}"].mean().reindex(A["coin"]).values
    def clt(g, y, x):
        X = g[x] - g[x].mean(); Y = g[y] - g[y].mean()
        b = (X*Y).sum()/(X**2).sum(); e = Y - b*X
        sc = (X*e).groupby(g["day"]).sum()
        return b, b/(np.sqrt((sc**2).sum())/(X**2).sum())
    def grid(k):
        return A[(A["i"] % k == 0) & A["inreg"]]
    out = {}
    res = []
    for k in [3, 5, 10]:
        g0 = grid(k)
        for L in [3, 5, 10, 20]:
            g = g0.dropna(subset=[f"pos{L}", f"wid{L}", f"x{k}"]).copy()
            g["inter"] = g[f"pos{L}"] * (-(g[f"wid{L}"] - g[f"wid{L}"].median()))
            g["ext"] = g[f"pos{L}"].abs()
            for xc in [f"pos{L}", f"wid{L}", "inter", "ext"]:
                b, t = clt(g, f"x{k}", xc)
                res.append({"h": k, "L": L, "x": xc.rstrip("0123456789") if xc.startswith(("pos","wid")) else xc,
                            "slope": b, "t": t, "n": len(g), "days": g["day"].nunique()})
    out["slopes h x lookback"] = pd.DataFrame(res)
    g = grid(3).dropna(subset=["pos3", "wid3", "x3"]).copy()
    g["wt"] = pd.qcut(g["wid3"], 3, labels=False)
    pr = []
    for wt, gg in g.groupby("wt"):
        b, t = clt(gg, "x3", "pos3")
        pr.append({"width tercile": wt, "slope pos": b, "t": t, "n": len(gg), "mean x3": gg["x3"].mean()})
    out["pos slope within width terciles h3"] = pd.DataFrame(pr)
    g10 = grid(10).dropna(subset=["pos20", "x10"]).copy()
    g10["pt"] = pd.qcut(g10["pos20"], 3, labels=False)
    out["x10 by pos20 tercile"] = g10.groupby("pt")["x10"].agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    g5 = grid(5).dropna(subset=["pos10", "x5"]).copy()
    g5["pt"] = pd.qcut(g5["pos10"], 3, labels=False)
    out["x5 by pos10 tercile"] = g5.groupby("pt")["x5"].agg(["mean", "count", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    pc = []
    for coin, gg in g.groupby("coin"):
        if len(gg) > 15:
            gg = gg.copy(); gg["inter"] = gg["pos3"]*(-(gg["wid3"]-g["wid3"].median()))
            pc.append({"coin": coin, "n": len(gg), "rho_inter": stats.spearmanr(gg["inter"], gg["x3"])[0],
                       "rho_ext": stats.spearmanr(gg["pos3"].abs(), gg["x3"])[0]})
    out["by coin h3"] = pd.DataFrame(pc)
    pc = []
    for coin, gg in g10.groupby("coin"):
        if len(gg) > 8:
            pc.append({"coin": coin, "n": len(gg), "rho_pos20": stats.spearmanr(gg["pos20"], gg["x10"])[0], "mean": gg["x10"].mean()})
    out["by coin h10 pos20"] = pd.DataFrame(pc)
    return out

import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            z = (r1 - r1.rolling(60, min_periods=20).mean()) / r1.rolling(60, min_periods=20).std()
            prior = c.shift(1) / c.shift(6) - 1
            hi10 = b["high"].rolling(10, min_periods=10).max()
            lo10 = b["low"].rolling(10, min_periods=10).min()
            pos = (c - lo10) / (hi10 - lo10)
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            df = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(len(b)), "z": z, "r1": r1,
                               "prior": prior, "pos": pos, "reg": reg, "fc": b["forecast"].astype(float),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in [1, 2, 3, 5, 7, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per h on grid
    def grid(h):
        g = A[A["i"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        return g
    def tstat(x, day):
        s = pd.DataFrame({"x": x - x.mean() + x.mean(), "d": day}).dropna()
        ds = s.groupby("d")["x"].sum()
        n = len(s)
        if n < 5: return np.nan
        # clustered t of mean
        m = s["x"].mean()
        dev = (s["x"] - m).groupby(s["d"]).sum()
        se = np.sqrt((dev**2).sum()) / n
        return m / se
    def slope_t(x, y, d):
        s = pd.DataFrame({"x": x, "y": y, "d": d}).dropna()
        if len(s) < 10: return (np.nan, np.nan, len(s))
        X = np.column_stack([np.ones(len(s)), s["x"]])
        beta, *_ = np.linalg.lstsq(X, s["y"].values, rcond=None)
        res = s["y"].values - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        sc = pd.DataFrame(X * res[:, None]).groupby(s["d"].values).sum().values
        G = sc.shape[0]
        V = XtXi @ (sc.T @ sc) @ XtXi * G / (G - 1)
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(s))
    hor = []
    for h in [1, 2, 3, 5, 7, 10]:
        g = grid(h)
        case = g[g["reg"] & (g["r1"] < 0) & (g["prior"] < 0)]
        allreg = g[g["reg"] & (g["r1"] < 0)]
        b, t, n = slope_t(-case["z"], case["ex"], case["day"])
        b2, t2, n2 = slope_t(-allreg["z"], allreg["ex"], allreg["day"])
        bp, tp, npos = slope_t(-allreg["pos"], allreg["ex"], allreg["day"])
        hor.append(dict(h=h, n=n, slope=b, t=t, mean_ex=case["ex"].mean(), t_mean=tstat(case["ex"], case["day"]),
                        n_alldown=n2, t_alldown_z=t2, t_alldown_lowpos=tp, mean_ex_alldown=allreg["ex"].mean()))
    out["by_horizon"] = pd.DataFrame(hor).round(4)
    g = grid(3)
    case = g[g["reg"] & (g["r1"] < 0) & (g["prior"] < 0)].copy()
    case["fz"] = -case["z"]
    case["q"] = pd.qcut(case["fz"], 4, labels=False, duplicates="drop")
    out["by_fall_quartile_h3"] = case.groupby("q").agg(n=("ex", "size"), fz=("fz", "mean"), ex=("ex", "mean"), tot=("f3", "mean")).round(4)
    out["by_coin_h3"] = case.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"), corr=("ex", lambda s: s.corr(case.loc[s.index, "fz"]))).round(4)
    out["by_year_h3"] = case.groupby("year").agg(n=("ex", "size"), ex=("ex", "mean"), corr=("ex", lambda s: s.corr(case.loc[s.index, "fz"]))).round(4)
    # prior fall depth
    case["pq"] = pd.qcut(case["prior"], 3, labels=False, duplicates="drop")
    out["by_priorfall_tercile_h3"] = case.groupby("pq").agg(n=("ex", "size"), prior=("prior", "mean"), ex=("ex", "mean"), corr=("ex", lambda s: s.corr(case.loc[s.index, "fz"]))).round(4)
    case["posq"] = pd.qcut(case["pos"], 3, labels=False, duplicates="drop")
    out["by_rangepos_tercile_h3"] = case.groupby("posq").agg(n=("ex", "size"), pos=("pos", "mean"), ex=("ex", "mean")).round(4)
    # range position on all down days in regime, by horizon slope already; tercile at h5
    g5 = grid(5)
    ad = g5[g5["reg"] & (g5["r1"] < 0)].copy()
    ad["posq"] = pd.qcut(ad["pos"], 4, labels=False, duplicates="drop")
    out["alldown_rangepos_q_h5"] = ad.groupby("posq").agg(n=("ex", "size"), pos=("pos", "mean"), ex=("ex", "mean")).round(4)
    return out

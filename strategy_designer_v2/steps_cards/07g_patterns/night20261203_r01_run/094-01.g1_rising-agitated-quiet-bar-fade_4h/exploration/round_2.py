import numpy as np, pandas as pd
from scipy import stats

def prep(data):
    rows = []
    for coin, wins in data["bars"].items():
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            rng = h - l
            b["rr"] = rng / rng.rolling(84, min_periods=42).mean()
            b["bar"] = c / o - 1
            b["r1"] = c / c.shift(6) - 1
            b["dh"] = c / h.rolling(84).max() - 1
            b["f6"] = c.shift(-6) / c - 1
            b["f18"] = c.shift(-18) / c - 1
            b["g1"] = c.shift(-1) / c - 1
            b["pos"] = np.arange(len(b)); b["win"] = w
            b["dayk"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            frames.append(b)
        B = pd.concat(frames)
        g = B[B["pos"] % 6 == 0]
        d6, s6 = g["f6"].mean(), g["f6"].std()
        g18 = B[B["pos"] % 18 == 0]; d18 = g18["f18"].mean()
        B["u6"] = B["f6"] - d6; B["u18"] = B["f18"] - d18
        B["barz"] = B["bar"] / (s6 / np.sqrt(6)); B["r1z"] = B["r1"] / s6
        B["coin"] = coin
        B["ra"] = (B["regime_trend"] == "rising") & (B["regime_agitation"] == "agitated")
        rows.append(B)
    return pd.concat(rows)

def daypooled_t(d, y):
    s = d.groupby("dayk")[y].sum()
    n = d.groupby("dayk")[y].count().sum()
    m = d[y].mean()
    dev = (d[y] - m).groupby(d["dayk"]).sum()
    se = np.sqrt((dev ** 2).sum()) / n
    return m / se, d["dayk"].nunique()

def explore(data):
    A = prep(data)
    RA = A[A["ra"]]
    out = {}
    # consistency across grid offsets for candidate patterns
    res = []
    for off in range(6):
        R = RA[(RA["pos"] % 6 == off)].dropna(subset=["u6", "barz", "dh", "rr", "r1z"])
        for col in ["barz", "r1z", "dh", "rr"]:
            q = pd.qcut(R[col].rank(method="first"), 5, labels=False)
            top = R[q == 4]["u6"]; bot = R[q == 0]["u6"]
            sl = stats.linregress(R[col].clip(R[col].quantile(.01), R[col].quantile(.99)), R["u6"])
            res.append({"off": off, "col": col, "top": top.mean(), "bot": bot.mean(),
                        "slope_t": sl.slope / sl.stderr, "n": len(R)})
    T = pd.DataFrame(res)
    out["slope t by offset"] = T.pivot(index="off", columns="col", values="slope_t").round(2)
    out["top quintile u6 by offset"] = T.pivot(index="off", columns="col", values="top").round(5)
    # pooled day-t for top quintile of barz, grid 0
    R = RA[RA["pos"] % 6 == 0].dropna(subset=["u6", "barz"])
    q = pd.qcut(R["barz"].rank(method="first"), 5, labels=False)
    for k in [0, 4]:
        t, nd = daypooled_t(R[q == k], "u6")
        out[f"barz q{k} u6 daypooled"] = f"mean={R[q==k]['u6'].mean():.5f} t={t:.2f} days={nd}"
    # same in other regimes for contrast
    O = A[(~A["ra"]) & (A["pos"] % 6 == 0) & (A["regime_trend"] != "unknown")].dropna(subset=["u6", "barz"])
    O["q"] = pd.qcut(O["barz"].rank(method="first"), 5, labels=False)
    gg = O.groupby("q")["u6"]
    t = gg.agg(["mean", "count"]); t["t"] = gg.apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
    out["barz quintiles outside RA"] = t.round(5)
    # book: largest gain/loss days context
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; dd.append(d)
    D = pd.concat(dd).dropna(subset=["book_return"])
    D = D[D["book_return"] != 0]
    out["book days nonzero"] = len(D)
    out["book corr with coin"] = round(D["book_return"].corr(D["coin_return"]), 3)
    q = pd.qcut(D["coin_return"].rank(method="first"), 5, labels=False)
    out["book by coin-day quintile"] = D.groupby(q)[["book_return", "coin_return"]].mean().round(5)
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t_ in wins.items():
            tr.append(t_)
    TR = pd.concat(tr)
    out["trades"] = f"n={len(TR)} mean gross={TR['profit_loss_percent'].mean():.4f} mean net={TR['net_profit_loss_percent'].mean():.4f} med dur h={TR['duration_minutes'].median()/60:.1f}"
    return out

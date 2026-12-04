import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        for h in H:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            o, hi, lo, c = b["open"], b["high"], b["low"], b["close"]
            rng = hi - lo
            mr = rng.shift(1).rolling(20).mean()
            pl = lo.shift(1).rolling(20).min()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "ts": ts.dt.floor("D"), "year": ts.dt.year,
                "reg": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values,
                "shadow": ((np.minimum(o, c) - lo) / mr).values,
                "clv": ((c - lo) / rng.replace(0, np.nan)).values,
                "pierce": ((pl - lo) / mr).values,
                "reclaim": (c >= pl).values, "broke": (lo < pl).values,
                "ret1": (c / c.shift(1) - 1).values})
            for h in H:
                d["f%d" % h] = (c.shift(-h) / c - 1).values
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in H:
        D["x%d" % h] = D["f%d" % h] - D["coin"].map(lambda k: drift[(k, h)])

    def stat(sub, h):
        s = sub[sub["pos"] % h == 0].dropna(subset=["x%d" % h])
        if len(s) < 3:
            return [len(s), np.nan, np.nan, np.nan]
        g = s.groupby("ts")["x%d" % h].sum()
        t = g.mean() / (g.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan
        return [len(s), len(g), s["x%d" % h].mean() * 100, t]

    R = D[D["reg"]]
    q67, q33 = R.shadow.quantile(.67), R.shadow.quantile(.33)
    groups = {
        "reg all": R,
        "reg sweep reclaim": R[R.broke & R.reclaim],
        "reg sweep close below": R[R.broke & ~R.reclaim],
        "reg shadow top third": R[R.shadow > q67],
        "reg shadow bottom third": R[R.shadow < q33],
        "reg long shadow clv>0.6": R[(R.shadow > q67) & (R.clv > 0.6)],
        "reg clv<0.2": R[R.clv < 0.2],
        "reg ret1 bottom 20%": R[R.ret1 < R.ret1.quantile(.2)],
        "reg ret1 top 20%": R[R.ret1 > R.ret1.quantile(.8)],
        "nonreg sweep reclaim": D[~D.reg & D.broke & D.reclaim],
    }
    out = []
    for k, s in groups.items():
        for h in H:
            out.append([k, h] + stat(s, h))
    T = pd.DataFrame(out, columns=["group", "h", "cases", "days", "mean_x_pct", "t"])

    res = {}
    for h in [3, 5]:
        s = R[R.pos % h == 0].dropna(subset=["shadow", "x%d" % h, "clv", "ret1"])
        for v in ["shadow", "clv", "ret1"]:
            lr = stats.linregress(s[v], s["x%d" % h])
            res["slope x%d on %s" % (h, v)] = "%.4f t=%.2f n=%d" % (lr.slope, lr.slope / lr.stderr, len(s))
    sr = R[R.broke & R.reclaim]
    return {
        "groups": T,
        "slopes": pd.Series(res),
        "sweep reclaim by coin x3": sr.groupby("coin")["x3"].agg(["count", "mean"]),
        "sweep reclaim by year x3": sr.groupby("year")["x3"].agg(["count", "mean"]),
        "reg days by coin x3": R.groupby("coin")["x3"].agg(["count", "mean"]),
        "share reg": float(D.reg.mean()),
    }

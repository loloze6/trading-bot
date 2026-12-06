import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            hi, lo, cl = b["high"], b["low"], b["close"]
            rng = hi - lo
            b["rng20"] = rng.rolling(20).mean() / cl
            b["r3"] = cl.pct_change(3)
            b["r3s"] = b["r3"] / b["rng20"]
            b["r5"] = cl.pct_change(5)
            b["clv3"] = (cl - lo.rolling(3).min()) / (hi.rolling(3).max() - lo.rolling(3).min())
            b["dhi20"] = cl / hi.rolling(20).max() - 1
            b["dhi20s"] = b["dhi20"] / b["rng20"]
            b["rr3"] = (hi.rolling(3).max() - lo.rolling(3).min()) / rng.rolling(20).mean()
            b["rr3dir"] = b["rr3"] * np.sign(b["r3"])
            for h in [3, 5, 10]:
                b[f"f{h}"] = cl.shift(-h) / cl - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["gain"] = b["postRebalance_current_allocation"] * (cl.shift(-1) / cl - 1)
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # coin drift per horizon
    for h in [3, 5, 10]:
        mu = {}
        for coin, g in df.groupby("coin"):
            mu[coin] = g[g["pos"] % h == 0][f"f{h}"].mean()
        df[f"e{h}"] = df[f"f{h}"] - df["coin"].map(mu)
    reg = df[df["inreg"]]
    def cl_t(gg, f, y):
        x = gg[f] - gg[f].mean()
        sl = (x * gg[y]).sum() / (x ** 2).sum()
        res = gg[y] - gg[y].mean() - sl * x
        s = (x * res).groupby(gg["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (x ** 2).sum()
        return sl / se, G
    summ = []
    for f in ["r3", "r3s", "r5", "clv3", "dhi20s", "rr3", "rr3dir"]:
        for h in [3, 5, 10]:
            ts = []
            for off in range(h):
                gg = reg[(reg["pos"] - off) % h == 0].dropna(subset=[f, f"e{h}"])
                ts.append(cl_t(gg, f, f"e{h}")[0])
            summ.append({"feat": f, "h": h, "t_mean_offsets": np.mean(ts), "t_min": np.min(ts), "t_max": np.max(ts), "n_off0": len(reg[reg["pos"] % h == 0].dropna(subset=[f, f"e{h}"]))})
    out["clustered t by horizon, offsets"] = pd.DataFrame(summ).round(3)
    # r3 quintiles at h5, pooled offsets (overlap; descriptive) and by year
    g = reg.dropna(subset=["r3", "e5"])
    q = pd.qcut(g["r3"], 5, labels=False)
    out["r3 quintile 5d excess (all bars, overlapping)"] = g.groupby(q)["e5"].agg(["mean", "count"]).round(4)
    g0 = reg[reg["pos"] % 5 == 0].dropna(subset=["r3", "e5"])
    out["r3 spearman by year (grid)"] = g0.groupby("yr").apply(lambda s: pd.Series({"rho": stats.spearmanr(s["r3"], s["e5"])[0], "n": len(s)})).round(3)
    out["r3 spearman by coin (grid)"] = g0.groupby("coin").apply(lambda s: pd.Series({"rho": stats.spearmanr(s["r3"], s["e5"])[0], "n": len(s)})).round(3)
    # book: biggest gain/loss days context
    rg = reg.dropna(subset=["gain"])
    qq = pd.qcut(rg["gain"].rank(method="first"), 10, labels=False)
    out["book gain deciles: context"] = rg.groupby(qq)[["gain", "r3", "rr3", "clv3", "forecast"]].mean().round(4)
    return out

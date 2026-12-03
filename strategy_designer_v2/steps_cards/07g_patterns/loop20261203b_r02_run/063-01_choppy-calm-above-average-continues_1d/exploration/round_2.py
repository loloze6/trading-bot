import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    H = [1, 2, 3, 5, 10]
    coin_mean = {}
    for coin, wins in data["bars"].items():
        for h in H:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    allr.append(c[i + h] / c[i] - 1)
            coin_mean[(coin, h)] = np.mean(allr) if allr else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd20 = r.rolling(20).std()
            rng = (b["high"] - b["low"]) / c
            f = pd.DataFrame({
                "dayrange": rng / sd20,
                "rangerel": rng / rng.rolling(20).mean(),
                "rawrange": rng,
                "ret1": r / sd20,
                "clv": (c - b["low"]) / (b["high"] - b["low"]),
                "upday": (r > 0).astype(float),
            })
            ts = pd.to_datetime(b["timestamp"])
            f["year"] = ts.dt.year; f["coin"] = coin
            f["day"] = ts.dt.floor("D")
            tr, ag = b["regime_trend"], b["regime_agitation"]
            f["reg"] = tr.astype(str) + "_" + ag.astype(str)
            for h in H:
                f[f"ex{h}"] = c.shift(-h) / c - 1 - coin_mean[(coin, h)]
                g = np.zeros(len(c), bool); g[list(range(0, len(c) - h, h))] = True
                f[f"g{h}"] = g
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    out = {}

    def daytslope(g, x, y):
        g = g.dropna(subset=[x, y])
        if len(g) < 20: return (len(g), np.nan, np.nan, np.nan)
        xs = (g[x] - g[x].mean()) / g[x].std()
        prod = xs * (g[y] - g[y].mean())
        s = prod.groupby(g["day"]).sum()
        D = len(s)
        t = s.mean() / (s.std() / np.sqrt(D)) if D > 2 else np.nan
        rho = stats.spearmanr(g[x], g[y]).correlation
        return (len(g), D, round(rho, 3), round(t, 2))

    tab = []
    for h in H:
        for reg in ["choppy_calm", "choppy_agitated", "rising_calm", "falling_calm", "rising_agitated", "falling_agitated"]:
            g = df[df[f"g{h}"] & (df["reg"] == reg)]
            for x in ["dayrange", "rangerel", "rawrange"]:
                n, D, rho, t = daytslope(g, x, f"ex{h}")
                tab.append({"h": h, "reg": reg, "x": x, "n": n, "days": D, "rho": rho, "t_day": t})
    out["range_vs_fwd_by_regime"] = pd.DataFrame(tab).query("reg=='choppy_calm' or x=='dayrange'").reset_index(drop=True)

    cc = df[(df["reg"] == "choppy_calm")]
    for h in [1, 5]:
        g = cc[cc[f"g{h}"]].dropna(subset=["dayrange", f"ex{h}"])
        q = pd.qcut(g["dayrange"], 4, labels=False, duplicates="drop")
        out[f"cc_h{h}_dayrange_quart_by_updown"] = g.groupby([q, "upday"])[f"ex{h}"].agg(["count", "mean"]).round(4)
        out[f"cc_h{h}_dayrange_by_coin"] = g.groupby("coin").apply(lambda z: pd.Series({"n": len(z), "rho": round(stats.spearmanr(z["dayrange"], z[f"ex{h}"]).correlation, 3)}))
        out[f"cc_h{h}_dayrange_by_year"] = g.groupby("year").apply(lambda z: pd.Series({"n": len(z), "rho": round(stats.spearmanr(z["dayrange"], z[f"ex{h}"]).correlation, 3)}))
        out[f"cc_h{h}_quart_means"] = g.groupby(q)[f"ex{h}"].agg(["count", "mean", "std"]).round(4)
    # book: daily book return vs prior-day dayrange in regime
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin
            bk.append(d)
    out["book_days_n"] = sum(len(x) for x in bk)
    return out

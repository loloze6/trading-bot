import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["r1"] = c.pct_change()
            rng = (b["high"] - b["low"]) / c
            b["rng_rel"] = rng / rng.rolling(20).mean()
            b["vol_rel"] = b["volume"] / b["volume"].rolling(20).mean()
            b["vol_rel5"] = b["volume"].rolling(5).mean() / b["volume"].rolling(60).mean()
            b["vol20"] = b["r1"].rolling(20).std()
            b["vol_ratio"] = b["r1"].rolling(10).std() / b["r1"].rolling(60).std()
            for h in (3, 5, 10):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    res = []
    for h in (3, 5, 10):
        g = A[A["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        G = g[g["fa"]].copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(drift)
        G = G.dropna(subset=["ex"])
        for f in ["vol_rel", "vol_rel5", "rng_rel", "vol20", "vol_ratio"]:
            d = G.dropna(subset=[f])
            if len(d) < 15: continue
            dm = d.groupby("day").agg(x=(f, "mean"), y=("ex", "mean"))
            sl = stats.linregress(dm["x"], dm["y"])
            q = d[f].rank(pct=True)
            top = d.loc[q > 0.5, "ex"]; bot = d.loc[q <= 0.5, "ex"]
            per_coin = d.groupby("coin").apply(lambda z: np.corrcoef(z[f], z["ex"])[0, 1] if len(z) > 4 else np.nan)
            res.append({"h": h, "feat": f, "n": len(d), "days": len(dm),
                        "top_half_minus_bot": top.mean() - bot.mean(),
                        "slope_t_daypooled": sl.slope / sl.stderr if sl.stderr > 0 else np.nan,
                        "corr_by_coin": ", ".join(f"{k[:3]}:{v:.2f}" for k, v in per_coin.items())})
        if h == 5:
            out["h5 fa by year"] = G.groupby("year")["ex"].agg(["count", "mean"])
    out["volume/volatility scan in falling agitated"] = pd.DataFrame(res)
    return out

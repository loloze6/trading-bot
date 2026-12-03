import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            vol = b["volume"].astype(float)
            up = (r > 0).astype(int)
            run = up.groupby((up != up.shift()).cumsum()).cumsum() * up
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "z": r / sd30,
                "lowclose": (b["high"] - b["close"]) / rng,          # 1 = close at low
                "upwick": (b["high"] - np.maximum(b["open"], b["close"])) / rng,
                "rangez": (rng / c.shift(1)) / sd30,
                "volz": np.log(vol / vol.rolling(30, min_periods=20).median()),
                "uprun": run,
                "ext50": c / c.rolling(50, min_periods=40).mean() - 1,
                "volratio": r.rolling(10).std() / r.rolling(60, min_periods=40).std(),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
            })
            for h in (1, 3, 5, 10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = {h: d[d.pos % h == 0].groupby("coin")[f"f{h}"].mean() for h in (1, 3, 5, 10, 20)}
    rc = d[d.rc].copy()
    out = {}
    # the real shock set: z<=-2 and close in lowest quarter (lowclose>=0.75)
    for name, m in [("shock z<=-2 lowclose>=.75", (rc.z <= -2) & (rc.lowclose >= 0.75)),
                    ("down z<=-1.5 any", rc.z <= -1.5),
                    ("up-day closing near low (z>0, lowclose>=.6)", (rc.z > 0) & (rc.lowclose >= 0.6))]:
        s = rc[m]; p = {}
        for h in (1, 3, 5, 10, 20):
            u = -(s[f"f{h}"] - s.coin.map(drift[h]))
            p[h] = pd.Series({"mean": u.mean(), "n": u.count(),
                              "t": u.mean()/(u.std()/np.sqrt(u.count())) if u.count() > 2 else np.nan})
        out[name] = pd.DataFrame(p).T
    def table(key, bins=5, hs=(3, 5, 10)):
        res = []
        for h in hs:
            s = rc[rc.pos % h == 0].dropna(subset=[key, f"f{h}"]).copy()
            s["u"] = -(s[f"f{h}"] - s.coin.map(drift[h]))
            s["bin"] = pd.qcut(s[key].rank(method="first"), bins, labels=False)
            g = s.groupby("bin")["u"].agg(["mean", "count", "std"])
            g["t"] = g["mean"]/(g["std"]/np.sqrt(g["count"])); g["h"] = h
            g["rho"] = stats.spearmanr(s[key], s["u"])[0]
            res.append(g.reset_index())
        return pd.concat(res)
    for k in ("upwick", "lowclose", "volz", "uprun", "ext50", "volratio", "rangez"):
        out[f"rc by {k}"] = table(k)
    # all-regime rc vs not: shock days elsewhere (rising agitated)
    return out

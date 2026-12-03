def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            sma = c.rolling(20).mean()
            vol = c.pct_change().rolling(20).std()
            z = (c - sma) / (sma * vol)
            ret5 = c / c.shift(5) - 1
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            for i in range(len(b)):
                if not fc.iloc[i] or np.isnan(z.iloc[i]):
                    continue
                r = {"coin": coin, "win": w, "pos": i, "z": z.iloc[i], "ret5": ret5.iloc[i],
                     "hour_dow": b["timestamp"].iloc[i] if False else None}
                for h in H:
                    if i + h < len(b):
                        r[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 - drift.get((coin, h), 0)
                    else:
                        r[f"f{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    d["zb"] = pd.cut(d["z"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out = {}
    # grid-sampled per horizon: positions multiple of h
    tabs = []
    for h in H:
        g = d[(d["pos"] % h == 0) & d[f"f{h}"].notna()]
        t = g.groupby("zb", observed=True)[f"f{h}"].agg(["count", "mean"])
        t["t"] = g.groupby("zb", observed=True)[f"f{h}"].apply(lambda x: x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan)
        t["h"] = h
        tabs.append(t.reset_index())
    out["unusual fwd move (not signed) by stretch bucket and horizon, falling calm"] = pd.concat(tabs)
    g = d[(d["pos"] % 10 == 0) & d["f10"].notna()]
    out["corr z vs f10 (spearman), n"] = f"{stats.spearmanr(g['z'], g['f10']).correlation:.3f}, n={len(g)}"
    g5 = d[(d["pos"] % 5 == 0) & d["f5"].notna()]
    out["corr z vs f5, n"] = f"{stats.spearmanr(g5['z'], g5['f5']).correlation:.3f}, n={len(g5)}"
    g["side"] = np.where(g["z"] > 0, "above", "below")
    out["f10 by coin and side of average"] = g.groupby(["coin", "side"])["f10"].agg(["count", "mean"])
    out["f10 by window, z<=-2 / z>=1"] = g[(g.z <= -2) | (g.z >= 1)].assign(s=lambda x: np.where(x.z > 0, "hi", "lo")).groupby(["win", "s"])["f10"].agg(["count", "mean"]).unstack()
    out["share falling calm bars"] = len(d)
    return out

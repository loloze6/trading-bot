def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    drift = {}
    for coin, wins in data["bars"].items():
        r = {3: [], 5: [], 10: []}
        for w, b in wins.items():
            c = b["close"].values.astype(float)
            for h in r:
                idx = np.arange(0, len(c) - h, h)
                r[h].extend(list(c[idx + h] / c[idx] - 1))
        drift[coin] = {h: np.mean(v) for h, v in r.items()}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            ret = c.pct_change(); sd = ret.rolling(20).std()
            fallz = (ret / sd).shift(2); slide = (c / c.shift(2) - 1) / sd
            for i in range(len(b)):
                rt, ra = b["regime_trend"].iloc[i], b["regime_agitation"].iloc[i]
                if f"{rt} {ra}" != "falling calm": continue
                if not (fallz.iloc[i] <= -1.5): continue
                d = {"coin": coin, "win": w, "pos": i, "fallz": fallz.iloc[i], "slide": slide.iloc[i],
                     "fc": b["forecast"].iloc[i], "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                for h in (3, 5, 10):
                    d[f"u{h}"] = -(c.iloc[i + h] / c.iloc[i] - 1 - drift[coin][h]) if i + h < len(b) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    def summ(g, col="u3", h=3):
        g = g.dropna(subset=[col]).copy(); g["cell"] = g["pos"] // h
        g = g.groupby(["coin", "win", "cell"]).first().reset_index()
        if len(g) < 3: return pd.Series({"n": len(g), "mean": g[col].mean(), "t_day": np.nan})
        dev = g.groupby("day")[col].apply(lambda x: (x - g[col].mean()).sum())
        se = np.sqrt((dev ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "mean": g[col].mean(), "t_day": g[col].mean() / se, "days": g["day"].nunique()})
    out = {}
    un = df[df["slide"] < 0].copy()
    un["band"] = pd.cut(un["fallz"], [-99, -3, -2.5, -2, -1.5], labels=["<-3", "-3..-2.5", "-2.5..-2", "-2..-1.5"])
    for h in (3, 5, 10):
        out[f"unrec by fall band u{h}"] = un.groupby("band").apply(lambda g: summ(g, f"u{h}", h))
    rec = df[df["slide"] >= 0].copy()
    rec["band"] = pd.cut(rec["fallz"], [-99, -3, -2.5, -2, -1.5], labels=["<-3", "-3..-2.5", "-2.5..-2", "-2..-1.5"])
    out["recovered by fall band u3"] = rec.groupby("band").apply(lambda g: summ(g))
    s2 = un[un["fallz"] <= -2].dropna(subset=["u3"])
    for h in (3, 5, 10):
        g = un[un["fallz"] <= -2].dropna(subset=[f"u{h}"])
        out[f"spearman fallz / slide vs u{h} (sharp unrec)"] = f"{stats.spearmanr(g['fallz'], g[f'u{h}'])[0]:.3f} / {stats.spearmanr(g['slide'], g[f'u{h}'])[0]:.3f}, n={len(g)}"
    rf = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True); c = b["close"].astype(float)
            for i in np.where(b["forecast"].values <= -2)[0]:
                if i + 3 < len(b):
                    rf.append({"fc": b["forecast"].iloc[i], "u3": -(c.iloc[i+3]/c.iloc[i]-1-drift[coin][3])})
    rf = pd.DataFrame(rf)
    out["record cases: n, spearman |fc| vs u3"] = f"n={len(rf)}, rho={stats.spearmanr(-rf['fc'], rf['u3'])[0]:.3f}, mean u3={rf['u3'].mean():.4f}"
    return out

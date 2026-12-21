import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [5, 10, 20]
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
            r1 = c.pct_change()
            vol = r1.rolling(20, min_periods=20).std()
            z1 = r1 / vol
            slide = (c / c.shift(2) - 1) / (vol * np.sqrt(2))
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for t in range(2, len(b)):
                if pd.isna(z1.iloc[t - 2]) or z1.iloc[t - 2] > -2:
                    continue
                if b["regime_agitation"].iloc[t] != "calm":
                    continue
                rec = dict(coin=coin, window=w, day=day.iloc[t], slide=slide.iloc[t],
                           fc=b["forecast"].iloc[t], trend=b["regime_trend"].iloc[t])
                for h in H:
                    if t + h < len(b):
                        rec[f"ex{h}"] = -(c.iloc[t + h] / c.iloc[t] - 1 - drift[(coin, h)])
                        rec[f"st{h}"] = rec[f"ex{h}"] / usual[(coin, h)]
                    else:
                        rec[f"ex{h}"] = np.nan; rec[f"st{h}"] = np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)

    def summ(g, col):
        g = g.dropna(subset=[col])
        if len(g) < 2:
            return pd.Series(dict(n=len(g), days=g["day"].nunique() if len(g) else 0, mean=np.nan, t=np.nan))
        s = g.groupby("day")[col].apply(lambda x: (x - g[col].mean()).sum())
        se = np.sqrt((s ** 2).sum()) / len(g)
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean=g[col].mean(), t=g[col].mean() / se))

    out = {}
    df["side"] = np.where(df["slide"] < 0, "slide", "bounce")
    out["trend x side, h10"] = df.groupby(["trend", "side"]).apply(lambda g: summ(g, "ex10"))
    out["trend x side, h20"] = df.groupby(["trend", "side"]).apply(lambda g: summ(g, "ex20"))
    out["trend x side, strength h20"] = df.groupby(["trend", "side"]).apply(lambda g: summ(g, "st20"))
    res = {}
    for tr in ["falling", "rising", "choppy"]:
        for h in [10, 20]:
            d = df[(df["trend"] == tr)].dropna(subset=[f"ex{h}", "slide"])
            if len(d) > 4:
                r = stats.spearmanr(-d["slide"], d[f"ex{h}"])
                sl = stats.linregress(-d["slide"], d[f"ex{h}"])
                res[f"{tr} h{h}"] = dict(n=len(d), rho=r[0], p=r[1], slope=sl.slope)
    out["grading: depth of slide vs short excess, by trend"] = pd.DataFrame(res).T
    f = df[df["trend"] == "falling"].copy()
    f["half"] = pd.qcut(f["slide"], 2, labels=["deeper", "shallower"])
    out["falling: slide halves"] = pd.concat({f"h{h}": f.groupby("half").apply(lambda g: summ(g, f"ex{h}")) for h in [10, 20]}, axis=1)
    out["falling by window-coin count"] = f.groupby("coin").apply(lambda g: summ(g, "ex20"))
    return out

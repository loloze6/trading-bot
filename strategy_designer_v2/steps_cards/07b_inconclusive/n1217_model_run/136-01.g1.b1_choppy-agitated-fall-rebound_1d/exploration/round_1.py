def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            fall = (-r / s20).clip(lower=0)
            rng = (b["high"] - b["low"]).astype(float)
            cl = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            n = len(b)
            for h in (1, 2, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if pd.isna(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     fwd=fwd.iloc[i], fall=fall.iloc[i], cl=cl.iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["unus"] = df["fwd"] - df["drift"]

    def summ(g):
        g = g[g["fall"] > 0]
        if len(g) < 5:
            return pd.Series(dict(n=len(g)))
        wm = (g["unus"] * g["fall"]).sum() / g["fall"].sum()
        dev = ((g["unus"] - wm) * g["fall"]).groupby(g["day"]).sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / g["fall"].sum()
        sp = stats.spearmanr(g["fall"], g["unus"])[0]
        return pd.Series(dict(n=len(g), days=D, wmean_pct=100 * wm, t=wm / se if se > 0 else np.nan,
                              mean_pct=100 * g["unus"].mean(), spearman=sp))

    df["reg"] = df["tr"] + " " + df["ag"]
    out = {}
    out["by regime x horizon"] = df.groupby(["reg", "h"]).apply(summ).unstack("h")["t"].round(2)
    out["by regime x horizon wmean%"] = df.groupby(["reg", "h"]).apply(summ).unstack("h")["wmean_pct"].round(2)
    ca = df[(df["tr"] == "choppy") & (df["ag"] == "agitated")]
    c2 = ca[ca["h"] == 2].copy()
    out["CA h2 by coin"] = c2.groupby("coin").apply(summ).round(3)
    out["CA h2 by year"] = c2.groupby("year").apply(summ).round(3)
    c2f = c2[c2["fall"] > 0].copy()
    c2f["fq"] = pd.qcut(c2f["fall"], 4, labels=False)
    out["CA h2 by fall quartile"] = c2f.groupby("fq").agg(n=("unus", "size"), mean_pct=("unus", lambda x: 100 * x.mean()),
                                                         fall_mean=("fall", "mean"))
    c2f["clq"] = pd.cut(c2f["cl"], [-0.01, 0.33, 0.66, 1.01], labels=["low", "mid", "high"])
    out["CA h2 by close location"] = c2f.groupby("clq").apply(summ).round(3)
    ch = df[(df["tr"] == "choppy")]
    out["choppy all h2 summary"] = summ(ch[ch["h"] == 2]).round(3)
    return out

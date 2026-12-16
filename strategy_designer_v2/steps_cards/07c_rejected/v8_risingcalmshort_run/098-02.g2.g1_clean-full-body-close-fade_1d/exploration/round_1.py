def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            o, hi, lo, c = df["open"], df["high"], df["low"], df["close"]
            rng = (hi - lo).replace(0, np.nan)
            loc = (c - lo) / rng
            body = (c - o) / rng
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=15).std().shift(1)
            z = r1 / sd
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            for h in H:
                idx = np.arange(0, len(df) - h, h)
                for i in idx:
                    if not rc.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, loc=loc.iloc[i], body=body.iloc[i],
                                     z=z.iloc[i], fr=fr, un=fr - drift[(coin, h)], yr=yr.iloc[i],
                                     ts=str(df["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows)
    out = {}
    def summ(g):
        n = len(g); m = g["un"].mean(); s = g["un"].std()
        return pd.Series(dict(n=n, mean_un_pct=100*m, t=m/(s/np.sqrt(n)) if n > 2 else np.nan,
                              mean_total_pct=100*g["fr"].mean()))
    d["locb"] = pd.cut(d["loc"], [-0.01, 0.2, 0.4, 0.6, 0.8, 0.95, 1.01])
    d["zb"] = pd.cut(d["z"], [-99, -1.5, -0.5, 0.5, 1.5, 99])
    d["bodyb"] = pd.cut(d["body"], [-1.01, -0.5, 0, 0.5, 0.9, 1.01])
    for h in [1, 2, 3, 5]:
        dh = d[d.h == h]
        out[f"h{h} by close location"] = dh.groupby("locb", observed=True).apply(summ)
        out[f"h{h} by scaled rise z"] = dh.groupby("zb", observed=True).apply(summ)
    for h in [1, 2, 3, 5, 10]:
        dh = d[d.h == h].dropna(subset=["z", "loc"])
        x = dh["loc"] * dh["z"].clip(lower=0)
        rho, p = stats.spearmanr(dh["loc"], dh["un"])
        rho2, p2 = stats.spearmanr(dh["z"], dh["un"])
        out[f"h{h} spearman loc/un, z/un, n"] = f"{rho:.3f} (p{p:.3f}); {rho2:.3f} (p{p2:.3f}); n {len(dh)}"
    d3 = d[d.h == 3]
    out["h3 by body share"] = d3.groupby("bodyb", observed=True).apply(summ)
    strong = d3[(d3["loc"] >= 0.8) & (d3["z"] > 0.5)]
    out["h3 strong close & up z>0.5 by coin"] = strong.groupby("coin").apply(summ)
    out["h3 strong close & up by year"] = strong.groupby("yr").apply(summ)
    weak = d3[(d3["loc"] <= 0.2) & (d3["z"] < -0.5)]
    out["h3 weak close & down by coin"] = weak.groupby("coin").apply(summ)
    out["h3 all rising calm by coin"] = d3.groupby("coin").apply(summ)
    return out

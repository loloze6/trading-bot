def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        drift = {}
        for h in (3, 5):
            rr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drift[h] = np.nanmean(rr) if rr else 0.0
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            oc = df[[k for k in df.columns if k.startswith("other_close_")]].astype(float)
            olr = np.log(oc / oc.shift(3))
            mkt = olr.mean(axis=1)
            coinlr = np.log(c / c.shift(3))
            gap = coinlr - mkt
            absm = mkt.abs().rolling(60, min_periods=20).mean()
            z = mkt / absm
            n = len(df)
            fc = df["forecast"].astype(float).fillna(0)
            for i in range(0, n, 3):
                if df["regime_trend"].iloc[i] != "rising":
                    continue
                m = mkt.iloc[i]; g = gap.iloc[i]
                if not (np.isfinite(m) and np.isfinite(g)) or m == 0:
                    continue
                s = np.sign(m)
                lag = (s * g) < 0
                rec = dict(coin=coin, w=w, ts=pd.Timestamp(df["timestamp"].iloc[i]).normalize(),
                           lag="lagger" if lag else "leader",
                           z=abs(z.iloc[i]) if np.isfinite(z.iloc[i]) else np.nan,
                           sgap=s * g, agit=df["regime_agitation"].iloc[i])
                for h in (3, 5):
                    if i + h < n:
                        r = c.iloc[i + h] / c.iloc[i] - 1
                        mr = (oc.iloc[i + h] / oc.iloc[i] - 1).mean()
                        rec[f"u{h}"] = s * (r - drift[h])
                        rec[f"m{h}"] = s * mr
                        rec[f"rel{h}"] = s * (r - mr)  # coin vs market later, market's way
                rows.append(rec)
    d = pd.DataFrame(rows)

    def tday(sub, col):
        x = sub.dropna(subset=[col]).groupby("ts")[col].sum()
        if len(x) < 3: return np.nan
        return x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))

    def summ(g):
        o = dict(n=len(g), days=g["ts"].nunique())
        for col in ("u3", "m3", "rel3", "u5", "rel5"):
            o[col] = g[col].mean(); o["t_" + col] = tday(g, col)
        return pd.Series(o)

    out = {}
    out["lag_vs_lead"] = d.groupby("lag").apply(summ)
    d["zq"] = pd.qcut(d["z"], 4, labels=["q1", "q2", "q3", "q4"])
    out["lag_by_zq"] = d.groupby(["lag", "zq"]).apply(summ)
    out["lag_by_agit"] = d.groupby(["lag", "agit"]).apply(summ)
    L = d[d.lag == "lagger"].copy()
    L["gq"] = pd.qcut(L["sgap"], 4, labels=["deepest", "g2", "g3", "shallow"])
    out["lagger_by_gapdepth_rel"] = L.groupby("gq").apply(summ)
    # z-quartile edges
    out["z_edges"] = pd.Series(d["z"].quantile([0.25, 0.5, 0.75]).values, index=["q25", "q50", "q75"])
    return out

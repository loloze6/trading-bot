def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # drift per horizon
        drift = {}
        for h in (1, 3, 5, 10):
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
            breadth = (np.sign(olr).mul(np.sign(mkt), axis=0) > 0).sum(axis=1) / olr.notna().sum(axis=1)
            coinlr = np.log(c / c.shift(3))
            gap = coinlr - mkt
            absm = mkt.abs().rolling(60, min_periods=20).mean().shift(0)
            z = mkt / absm
            n = len(df)
            for i in range(0, n, 3):
                if df["regime_trend"].iloc[i] != "rising":
                    continue
                m = mkt.iloc[i]; g = gap.iloc[i]
                if not np.isfinite(m) or not np.isfinite(g):
                    continue
                lag = (m > 0 and g < 0) or (m < 0 and g > 0)
                if not lag:
                    continue
                s = np.sign(m)
                rec = dict(coin=coin, w=w, year=pd.Timestamp(df["timestamp"].iloc[i]).year,
                           ts=pd.Timestamp(df["timestamp"].iloc[i]).normalize(),
                           side="up" if s > 0 else "down", z=abs(z.iloc[i]) if np.isfinite(z.iloc[i]) else np.nan,
                           gapabs=abs(g), breadth=breadth.iloc[i], agit=df["regime_agitation"].iloc[i],
                           fc=df["forecast"].iloc[i])
                for h in (1, 3, 5, 10):
                    if i + h < n:
                        r = c.iloc[i + h] / c.iloc[i] - 1
                        rec[f"u{h}"] = s * (r - drift[h])
                        # market's later move (did market reverse?)
                        mr = (oc.iloc[i + h] / oc.iloc[i] - 1).mean()
                        rec[f"m{h}"] = s * mr
                rows.append(rec)
    d = pd.DataFrame(rows)

    def tday(sub, col="u3"):
        x = sub.dropna(subset=[col]).groupby("ts")[col].sum()
        if len(x) < 3: return np.nan
        return x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))

    def summ(g, col="u3"):
        return pd.Series(dict(n=len(g), days=g["ts"].nunique(), mean=g[col].mean(), t_day=tday(g, col)))

    out = {}
    out["all_by_horizon"] = pd.DataFrame({h: summ(d, f"u{h}") for h in (1, 3, 5, 10)}).T
    out["market_later_signed"] = pd.DataFrame({h: summ(d, f"m{h}") for h in (1, 3, 5, 10)}).T
    out["by_side"] = d.groupby("side").apply(summ)
    out["by_agitation"] = d.groupby("agit").apply(summ)
    out["by_side_agit"] = d.groupby(["side", "agit"]).apply(summ)
    d["zq"] = pd.qcut(d["z"], 4, labels=["q1", "q2", "q3", "q4"])
    out["by_z_quartile"] = d.groupby("zq").apply(summ)
    d["gq"] = pd.qcut(d["gapabs"], 4, labels=["g1", "g2", "g3", "g4"])
    out["by_gap_quartile"] = d.groupby("gq").apply(summ)
    d["bq"] = pd.cut(d["breadth"], [0, 0.6, 0.8, 0.95, 1.01])
    out["by_breadth"] = d.groupby("bq").apply(summ)
    out["by_year"] = d.groupby("year").apply(summ)
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_side_zq"] = d.groupby(["side", "zq"]).apply(summ)
    return out

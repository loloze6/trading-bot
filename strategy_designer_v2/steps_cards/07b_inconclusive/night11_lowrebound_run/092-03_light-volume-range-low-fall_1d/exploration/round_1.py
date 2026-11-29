def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    # drift per coin per horizon from non-overlapping grid
    drift = {}
    for coin, ws in bars.items():
        for H in (3, 5, 10):
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - H, H):
                    rs.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(rs) if rs else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]; v = df["volume"]
            low30 = c.rolling(30, min_periods=30).min()
            dist = (c / low30 - 1) * 100
            r30 = (c / c.shift(30) - 1) * 100
            vr = np.log(v / v.shift(1).rolling(30, min_periods=30).mean())
            yr = pd.to_datetime(df["timestamp"]).dt.year
            for i in range(0, len(df), 5):
                if not (dist.iloc[i] <= 2 and -10 <= r30.iloc[i] <= 10):
                    continue
                rec = dict(coin=coin, w=w, year=yr.iloc[i], r30=r30.iloc[i], vr=vr.iloc[i],
                           fc=df["forecast"].iloc[i])
                for H in (3, 5, 10):
                    if i + H < len(df):
                        rec[f"u{H}"] = -(c.iloc[i + H] / c.iloc[i] - 1 - drift[(coin, H)])
                        rec[f"t{H}"] = -(c.iloc[i + H] / c.iloc[i] - 1)
                rows.append(rec)
    d = pd.DataFrame(rows)
    def summ(g, col="u5"):
        x = g[col].dropna()
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan))
    out = {}
    out["all_situation_by_H"] = pd.DataFrame({H: summ(d, f"u{H}") for H in ("3", "5", "10")}).T if False else pd.DataFrame({f"u{H}": summ(d, f"u{H}") for H in (3, 5, 10)}).T
    d["shortbet"] = d["fc"] <= -2
    out["by_bet"] = d.groupby("shortbet").apply(summ)
    d["vq"] = pd.qcut(d["vr"], 3, labels=["light", "mid", "heavy"])
    out["by_volume_tercile_u5"] = d.groupby("vq").apply(summ)
    out["by_volume_tercile_u10"] = d.groupby("vq").apply(lambda g: summ(g, "u10"))
    d["rq"] = pd.cut(d["r30"], [-10, -5, -2, 2, 5, 10])
    out["by_r30_u5"] = d.groupby("rq").apply(summ)
    out["by_coin_u5"] = d.groupby("coin").apply(summ)
    out["by_year_u5"] = d.groupby("year").apply(summ)
    sb = d[d.shortbet]
    out["bets_by_coin"] = sb.groupby("coin").apply(summ)
    out["bets_by_year"] = sb.groupby("year").apply(summ)
    out["spearman_vr_u5"] = stats.spearmanr(d["vr"], d["u5"], nan_policy="omit").correlation
    out["spearman_vr_u10"] = stats.spearmanr(d["vr"], d["u10"], nan_policy="omit").correlation
    return out

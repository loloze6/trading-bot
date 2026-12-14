def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5]
    rows = []
    for coin, wins in data["bars"].items():
        # coin drift per horizon: non-overlapping grid over all windows
        drift = {}
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[h] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd
            vr = b["volume"] / b["volume"].shift(1).rolling(20).mean()
            ca = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            for i in np.where((z >= 2) & ca)[0]:
                d = {"coin": coin, "win": w, "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "z": z.iloc[i], "vr": vr.iloc[i], "r0": r.iloc[i],
                     "fc": b["forecast"].iloc[i], "sd": sd.iloc[i]}
                for h in H:
                    if i + h < len(c):
                        d[f"f{h}"] = -(c.iloc[i + h] / c.iloc[i] - 1 - drift[h])
                    else:
                        d[f"f{h}"] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    def summ(g):
        res = {"n": len(g), "days": g["day"].nunique()}
        for h in H:
            s = g.dropna(subset=[f"f{h}"]).groupby("day")[f"f{h}"].sum()
            m = g[f"f{h}"].mean()
            t = s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan
            res[f"mean_f{h}"] = m; res[f"t_f{h}"] = t
        return pd.Series(res)
    out["all"] = summ(df).to_frame().T
    out["forecast_neg_only"] = summ(df[df["fc"] < 0]).to_frame().T
    out["forecast_zero"] = summ(df[df["fc"] >= 0]).to_frame().T
    df["vr_t"] = pd.qcut(df["vr"], 3, labels=["light", "mid", "heavy"])
    out["by_volume_tercile"] = df.groupby("vr_t").apply(summ)
    df["z_t"] = pd.qcut(df["z"], 3, labels=["z_low", "z_mid", "z_high"])
    out["by_rally_size"] = df.groupby("z_t").apply(summ)
    out["by_coin"] = df.groupby("coin").apply(summ)
    out["by_year"] = df.groupby("year").apply(summ)
    out["corr_vr_f1"] = df[["vr", "f1", "f2", "f3"]].corr(method="spearman").loc["vr"]
    out["corr_z_f1"] = df[["z", "f1", "f2", "f3"]].corr(method="spearman").loc["z"]
    return out

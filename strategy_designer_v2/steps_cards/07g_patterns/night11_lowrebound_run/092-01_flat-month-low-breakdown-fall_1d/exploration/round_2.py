def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    recs = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); n = len(b)
            if n < 40: continue
            r1 = c.pct_change()
            ret30 = c / c.shift(30) - 1
            lo = c.rolling(30, min_periods=30).min(); hi = c.rolling(30, min_periods=30).max()
            pos = (c - (hi + lo) / 2) / ((hi - lo) / 2)
            vrel = b["volume"] / b["volume"].rolling(20).mean()
            vol30 = r1.rolling(30).std()
            ts = pd.to_datetime(b["timestamp"])
            for H in (5, 10):
                fwd = c.shift(-H) / c - 1
                # base grid for drift and sd
                for i in range(0, n - H, H):
                    recs.append(dict(kind="grid", H=H, coin=coin, w=w, fwd=fwd.iloc[i], day=str(ts.iloc[i].date()), year=ts.iloc[i].year,
                                     pos=np.nan, ret30=np.nan, vrel=np.nan, vol30=np.nan))
                # cases: first bar in each grid cell with pos <= -0.8 (low) or >= 0.8 (high)
                for side, cond in (("low", pos <= -0.8), ("high", pos >= 0.8)):
                    for i0 in range(0, n - H, H):
                        for i in range(i0, min(i0 + H, n - H)):
                            if bool(cond.iloc[i]) and not np.isnan(ret30.iloc[i]):
                                recs.append(dict(kind=side, H=H, coin=coin, w=w, fwd=fwd.iloc[i], day=str(ts.iloc[i].date()),
                                                 year=ts.iloc[i].year, pos=pos.iloc[i], ret30=ret30.iloc[i],
                                                 vrel=vrel.iloc[i], vol30=vol30.iloc[i]))
                                break
    d = pd.DataFrame(recs).dropna(subset=["fwd"])
    g = d[d.kind == "grid"]
    drift = g.groupby(["H", "coin"])["fwd"].mean(); sd = g.groupby(["H", "coin"])["fwd"].std()
    sd30 = d[d.kind != "grid"].groupby("coin")["ret30"].std()
    d = d[d.kind != "grid"].copy()
    key = list(zip(d["H"], d["coin"]))
    d["ex"] = d["fwd"].values - drift.reindex(key).values
    d["z"] = d["ex"].values / sd.reindex(key).values
    d["r30z"] = d["ret30"] / d["coin"].map(sd30)
    d["absz"] = d["r30z"].abs()
    def summ(x):
        dd = x.groupby("day")["ex"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series({"n": len(x), "days": len(dd), "mean_ex": x["ex"].mean(), "mean_z": x["z"].mean(), "t_day": t})
    for side in ("low", "high"):
        for H in (5, 10):
            s = d[(d.kind == side) & (d.H == H)]
            out[f"{side}_H{H}_by_r30z"] = s.groupby(pd.qcut(s["r30z"], 5)).apply(summ)
            rho, p = stats.spearmanr(s["r30z"], s["ex"])
            out[f"{side}_H{H}_spearman_r30z_ex"] = f"rho {rho:.3f} p {p:.4f} n {len(s)}"
    s = d[(d.kind == "low") & (d.H == 5)]
    flat = s[s["absz"] < s["absz"].median()]
    out["low_H5_flathalf_by_year"] = flat.groupby("year").apply(summ)
    out["low_H5_flathalf_by_coin"] = flat.groupby("coin").apply(summ)
    out["low_H5_flathalf_by_vrel"] = flat.dropna(subset=["vrel"]).groupby(pd.qcut(flat["vrel"].dropna(), 3)).apply(summ)
    out["low_H5_neg_only_by_r30z"] = s[s.r30z <= 0].groupby(pd.qcut(s[s.r30z <= 0]["r30z"], 4)).apply(summ)
    h = d[(d.kind == "high") & (d.H == 5)]
    flath = h[h["absz"] < h["absz"].median()]
    out["high_H5_flathalf_by_year"] = flath.groupby("year").apply(summ)
    out["high_H5_flathalf_by_coin"] = flath.groupby("coin").apply(summ)
    return out

def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = [col for col in b.columns if col.startswith("other_close_")]
            O = b[oc].astype(float).values
            n = len(b)
            for t in range(3, n):
                prev = O[t-3]; cur = O[t]
                ok = ~np.isnan(prev) & ~np.isnan(cur)
                if ok.sum() < 3: continue
                r = {"coin": coin, "w": w, "pos": t, "own3": c[t]/c[t-3]-1,
                     "fs": np.mean((cur[ok]/prev[ok]-1) < 0),
                     "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t],
                     "day": pd.Timestamp(b["timestamp"].iloc[t]).normalize(),
                     "year": pd.Timestamp(b["timestamp"].iloc[t]).year}
                for h in (1, 2, 3, 5, 10):
                    r[f"f{h}"] = c[t+h]/c[t]-1 if t+h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)

    def ct(x, col="u"):
        x = x.dropna(subset=[col])
        if len(x) < 5: return pd.Series({"n": len(x), "days": np.nan, "mean%": np.nan, "t_cl": np.nan})
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev**2).sum()) / len(x)
        return pd.Series({"n": len(x), "days": dev.size, "mean%": 100*m, "t_cl": m/se if se > 0 else np.nan})

    out = {}
    for h in (1, 2, 3, 5, 10):
        g = d[d["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["u"] = g[f"f{h}"] - g["coin"].map(drift)
        sit = g[(g["own3"] < 0) & (g["fs"] > 0.5)].copy()
        sit["fsb"] = np.where(sit["fs"] > 0.8, ">.8", ".5-.8")
        out[f"h{h}_sit_by_agit"] = sit.groupby("agit").apply(ct)
        out[f"h{h}_sit_by_agit_fsb"] = sit.groupby(["agit", "fsb"]).apply(ct)
        if h == 5:
            out["h5_sit_by_trend_agit"] = sit.groupby(["trend", "agit"]).apply(ct)
            out["h5_sit_agitated_by_year"] = sit[sit["agit"] == "agitated"].groupby("year").apply(ct)
            out["h5_sit_agitated_by_coin"] = sit[sit["agit"] == "agitated"].groupby("coin").apply(ct)
            out["h5_sit_agitated_by_window"] = sit[sit["agit"] == "agitated"].groupby("w").apply(ct)
            a = sit[sit["agit"] == "agitated"]
            out["h5_agitated_corr_fs_u"] = float(a[["fs", "u"]].dropna().corr().iloc[0, 1])
            # all agitated bars, any situation, for baseline
            out["h5_all_by_agit"] = g.groupby("agit").apply(ct)
            # mirror: own up with most others up
            mir = g[(g["own3"] > 0) & (g["fs"] < 0.5)].copy()
            out["h5_mirror_rise_by_agit"] = mir.groupby("agit").apply(ct)
    return out

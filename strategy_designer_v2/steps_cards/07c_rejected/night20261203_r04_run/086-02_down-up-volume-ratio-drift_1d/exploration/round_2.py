def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r = c.pct_change()
            dn = (r < 0); up = (r > 0)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "reg": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm"),
                               "ret20": c / c.shift(20) - 1})
            for L in [10, 20, 40]:
                dv = v.where(dn).rolling(L, min_periods=3).mean()
                uv = v.where(up).rolling(L, min_periods=3).mean()
                df[f"sk{L}"] = np.log(dv / uv)
            for h in [3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["year"] = pd.to_datetime(b["timestamp"]).dt.year
            df["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in [3, 5, 10]:
        g = d[d["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        g = g[g["reg"]]
        for L in [10, 20, 40]:
            gg = g.dropna(subset=[f"sk{L}", "ex"])
            upheavy = gg[gg[f"sk{L}"] < 0]; dnheavy = gg[gg[f"sk{L}"] >= 0]
            # graded: weight = max(-skew,0); clustered by day
            wgt = (-gg[f"sk{L}"]).clip(lower=0)
            sub = gg[wgt > 0]; ww = wgt[wgt > 0]
            mw = (sub["ex"] * ww).sum() / ww.sum()
            dev = ((sub["ex"] - mw) * ww).groupby(sub["day"]).sum()
            G = len(dev)
            se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / ww.sum()
            slope_t = stats.linregress(gg[f"sk{L}"], gg["ex"])
            res.append({"h": h, "L": L, "n": len(gg),
                        "ex_upheavy": upheavy["ex"].mean(), "n_up": len(upheavy),
                        "ex_dnheavy": dnheavy["ex"].mean(), "n_dn": len(dnheavy),
                        "wmean_upheavy_graded": mw, "t_graded": mw / se, "days": G,
                        "slope": slope_t.slope, "t_slope": slope_t.slope / slope_t.stderr,
                        "raw_upheavy": upheavy[f"f{h}"].mean()})
    out["upheavy_vs_dnheavy"] = pd.DataFrame(res)
    h = 5
    g = d[d["pos"] % h == 0].copy()
    drift = g.groupby("coin")[f"f{h}"].mean()
    g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
    g = g[g["reg"]].dropna(subset=["sk20", "ex"])
    g["upheavy"] = g["sk20"] < 0
    out["h5_coin_upheavy"] = g.groupby(["coin", "upheavy"])["ex"].agg(["mean", "count"])
    out["h5_win_upheavy"] = g.groupby(["win", "upheavy"])["ex"].agg(["mean", "count"]).unstack()
    g["skq"] = pd.qcut(g["sk20"], 4, labels=False)
    out["h5_skew_quartiles"] = g.groupby("skq")[["sk20", "ex", "f5"]].mean().assign(n=g.groupby("skq").size())
    return out

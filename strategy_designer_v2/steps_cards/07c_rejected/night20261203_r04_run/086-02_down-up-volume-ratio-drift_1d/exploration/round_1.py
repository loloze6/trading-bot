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
            dv = (v.where(dn)).rolling(20, min_periods=5).mean()
            uv = (v.where(up)).rolling(20, min_periods=5).mean()
            skew = np.log(dv / uv)
            ret20 = c / c.shift(20) - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "skew": skew, "ret20": ret20,
                               "fc": b["forecast"].astype(float),
                               "fc_reg": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")})
            for h in [1, 3, 5, 10, 20]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            df["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # normal drift per coin per h on grid
    res = []
    for h in [1, 3, 5, 10, 20]:
        g = d[d["pos"] % h == 0].copy()
        drift = g.groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
        gr = g[g["fc_reg"]].dropna(subset=["skew", "ex"])
        rho, p = stats.spearmanr(gr["skew"], gr["ex"])
        q = pd.qcut(gr["skew"], 3, labels=["low", "mid", "high"])
        m = gr.groupby(q, observed=True)["ex"].agg(["mean", "count"])
        hi = gr.loc[q == "high", "ex"]; lo = gr.loc[q == "low", "ex"]
        t = stats.ttest_ind(hi, lo, equal_var=False).statistic
        res.append({"h": h, "n": len(gr), "spearman": rho, "p": p,
                    "ex_low": m.loc["low", "mean"], "ex_mid": m.loc["mid", "mean"],
                    "ex_high": m.loc["high", "mean"], "t_high_minus_low": t,
                    "raw_mean_inreg": gr[f"f{h}"].mean()})
    out["horizons_inregime_skew_terciles"] = pd.DataFrame(res)
    # by coin, h=5
    h = 5
    g = d[d["pos"] % h == 0].copy()
    drift = g.groupby("coin")[f"f{h}"].mean()
    g["ex"] = g[f"f{h}"] - g["coin"].map(drift)
    gr = g[g["fc_reg"]].dropna(subset=["skew", "ex"])
    gr["pos_skew"] = gr["skew"] > 0
    out["by_coin_h5"] = gr.groupby(["coin", "pos_skew"])["ex"].agg(["mean", "count"])
    out["by_year_h5"] = gr.groupby(["year", "pos_skew"])["ex"].agg(["mean", "count"])
    # interaction with 20d return
    gr["r20q"] = pd.qcut(gr["ret20"], 2, labels=["deep", "shallow"])
    out["by_ret20_h5"] = gr.groupby(["r20q", "pos_skew"], observed=True)["ex"].agg(["mean", "count"])
    # out-of-regime for contrast
    go = g[~g["fc_reg"]].dropna(subset=["skew", "ex"])
    out["outregime_h5_spearman"] = float(stats.spearmanr(go["skew"], go["ex"])[0])
    out["coin_drift_h5"] = drift
    out["share_inreg_by_coin"] = d.groupby("coin")["fc_reg"].mean()
    return out

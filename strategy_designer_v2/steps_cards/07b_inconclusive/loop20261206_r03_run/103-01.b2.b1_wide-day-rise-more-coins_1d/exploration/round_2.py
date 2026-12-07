def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            rng = b["high"] - b["low"]
            rr = rng / rng.rolling(20, min_periods=20).mean() - 1
            rr60 = rng / rng.shift(1).rolling(60, min_periods=40).mean() - 1
            up = (b["close"] > b["close"].shift(1)).astype(float)
            up[b["close"].shift(1).isna()] = np.nan
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in (2, 3, 4):
                fwd = b["close"].shift(-h) / b["close"] - 1
                idx = np.arange(0, len(b), h)
                rows.append(pd.DataFrame({"coin": coin, "h": h,
                    "fwd": fwd.values[idx], "rr": rr.values[idx], "rr60": rr60.values[idx],
                    "up": up.values[idx], "fc": b["forecast"].values[idx],
                    "tr": b["regime_trend"].values[idx], "ag": b["regime_agitation"].values[idx],
                    "year": yr.values[idx], "ts": b["timestamp"].values[idx]}))
    D = pd.concat(rows).dropna(subset=["fwd"])
    D["drift"] = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["sd"] = D.groupby(["coin", "h"])["fwd"].transform("std")
    D["ex"] = D["fwd"] - D["drift"]
    D["z"] = D["ex"] / D["sd"]
    R = D[(D.tr == "rising") & (D.ag == "agitated")].dropna(subset=["rr"]).copy()
    R["day"] = pd.to_datetime(R["ts"]).dt.floor("D")

    def dayt(df):
        s = df["ex"]; n = len(s)
        if n < 3: return pd.Series({"n": n, "ex": s.mean(), "t": np.nan, "z": df["z"].mean()})
        m = s.mean(); dev = (s - m).groupby(df["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "ex": m, "t": m / se if se > 0 else np.nan, "z": df["z"].mean()})

    out = {}
    hz = []
    for h in (2, 3, 4):
        r = R[R.h == h].copy()
        cut = r["rr"].quantile(0.8)
        top = r[r.rr >= cut]; rest = r[r.rr < cut]
        a = dayt(top); b_ = dayt(rest)
        lr = np.log1p(r["rr"].clip(lower=-0.99))
        c_lin = np.corrcoef(r["rr"], r["ex"])[0, 1]
        c_sq = np.corrcoef(r["rr"].clip(lower=0) ** 2, r["ex"])[0, 1]
        hz.append({"h": h, "n": len(r), "top20_cut": cut, "top_n": a["n"], "top_ex": a["ex"], "top_t": a["t"], "top_z": a["z"],
                   "rest_ex": b_["ex"], "rest_t": b_["t"], "corr_lin": c_lin, "corr_pos_sq": c_sq})
    out["top20_by_h"] = pd.DataFrame(hz)
    r3 = R[R.h == 3].copy()
    cut = r3["rr"].quantile(0.8)
    top = r3[r3.rr >= cut]
    out["h3_top_by_up"] = top.groupby("up").apply(dayt)
    out["h3_top_by_coin"] = top.groupby("coin").apply(dayt)
    out["h3_top_by_year"] = top.groupby("year").apply(dayt)
    r3["dec"] = pd.qcut(r3["rr"], 10, labels=False, duplicates="drop")
    out["h3_deciles_rr"] = r3.groupby("dec").apply(dayt)
    r3b = r3.dropna(subset=["rr60"]).copy()
    r3b["q"] = pd.qcut(r3b["rr60"], 5, labels=False, duplicates="drop")
    out["h3_quintiles_rr60"] = r3b.groupby("q").apply(dayt)
    f = r3[r3.fc.notna()].copy()
    f["fpos"] = f["fc"] > 0
    out["h3_forecast_pos"] = f.groupby("fpos").apply(dayt)
    fp = f[f.fc > 0].copy()
    fp["q"] = pd.qcut(fp["fc"], 3, labels=False, duplicates="drop")
    out["h3_forecast_terciles"] = fp.groupby("q").apply(dayt)
    return out

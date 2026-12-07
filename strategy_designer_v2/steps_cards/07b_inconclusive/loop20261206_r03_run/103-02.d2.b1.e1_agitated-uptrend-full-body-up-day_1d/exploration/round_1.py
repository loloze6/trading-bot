def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for H in [1, 3, 5, 10]:
        for coin, ws in bars.items():
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - H, H)
                rs += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(rs) if rs else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            o, h, l, c = df.open.values, df.high.values, df.low.values, df.close.values
            rng = (h - l) / c
            sw = pd.Series(rng).rolling(60, min_periods=20).mean().shift(1).values
            n = len(df)
            for i in range(0, n, 5):
                if not (df.regime_trend.iloc[i] == "rising" and df.regime_agitation.iloc[i] == "agitated"):
                    continue
                r = {"coin": coin, "w": int(w[1:]), "upshare": max(0, c[i] - o[i]) / (h[i] - l[i]) if h[i] > l[i] else 0,
                     "body": (c[i] - o[i]) / (h[i] - l[i]) if h[i] > l[i] else 0,
                     "clv": (c[i] - l[i]) / (h[i] - l[i]) if h[i] > l[i] else 0.5,
                     "relrng": rng[i] / sw[i] if sw[i] > 0 else np.nan,
                     "ts": df.timestamp.iloc[i]}
                for H in [1, 3, 5, 10]:
                    r[f"u{H}"] = c[i + H] / c[i] - 1 - drift[(coin, H)] if i + H < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    def tt(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / x.std() * np.sqrt(len(x)) if len(x) > 2 else np.nan})
    out["n_cases"] = len(d)
    out["by_horizon_all"] = pd.DataFrame({H: tt(d[f"u{H}"]) for H in [1, 3, 5, 10]}).T
    d["up"] = d.body > 0
    out["by_updown_h"] = pd.concat({ud: pd.DataFrame({H: tt(g[f"u{H}"]) for H in [1, 3, 5, 10]}).T for ud, g in d.groupby("up")})
    d["shq"] = pd.cut(d.body, [-1, -0.5, 0, 0.33, 0.66, 1.01])
    out["by_body_bin_u5"] = d.groupby("shq")["u5"].apply(tt).unstack()
    out["by_body_bin_u10"] = d.groupby("shq")["u10"].apply(tt).unstack()
    d["rq"] = pd.qcut(d.relrng, 4, labels=False)
    out["by_range_q_u5"] = d.groupby("rq")["u5"].apply(tt).unstack()
    out["by_range_q_u10"] = d.groupby("rq")["u10"].apply(tt).unstack()
    out["by_range_q_x_up_u5"] = d.groupby(["rq", "up"])["u5"].apply(tt).unstack()
    out["by_coin_u5"] = d.groupby("coin")["u5"].apply(tt).unstack()
    out["by_window_u5"] = d.groupby("w")["u5"].apply(tt).unstack()
    out["by_year_u5"] = d.groupby(pd.to_datetime(d.ts).dt.year)["u5"].apply(tt).unstack()
    corr = {}
    for v in ["upshare", "body", "clv", "relrng"]:
        for H in [1, 3, 5, 10]:
            x = d[[v, f"u{H}"]].dropna()
            rr, p = stats.spearmanr(x[v], x[f"u{H}"])
            corr[(v, H)] = rr
    out["spearman"] = pd.Series(corr).unstack()
    out["clv_q_u5"] = d.groupby(pd.qcut(d.clv, 4, labels=False))["u5"].apply(tt).unstack()
    return out

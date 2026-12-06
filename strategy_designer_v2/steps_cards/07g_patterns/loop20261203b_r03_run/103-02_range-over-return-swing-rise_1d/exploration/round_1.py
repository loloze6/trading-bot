def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=15).std()
            rng = (b["high"] - b["low"]) / c
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "rng_sd": rng / sd20,
                "rng_rel60": rng / rng.rolling(60, min_periods=20).mean(),
                "ret1": r1, "ret1_sd": r1 / sd20,
                "clv": ((c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)),
                "ret5_past": c / c.shift(5) - 1,
                "ret20_past": c / c.shift(20) - 1,
                "dist_hi20": c / b["high"].rolling(20, min_periods=10).max() - 1,
                "sd20": sd20,
                "sd_ratio": sd20 / r1.rolling(90, min_periods=40).std(),
                "fwd5": c.shift(-5) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "reg": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # coin drift over 5 bars, grid on all windows
    g_all = d[(d.pos % 5 == 0) & d.fwd5.notna()]
    drift = g_all.groupby("coin")["fwd5"].mean()
    d["ex5"] = d["fwd5"] - d["coin"].map(drift)
    reg = d[d.reg & (d.pos % 5 == 0) & d.ex5.notna()].copy()
    out = {"n_reg_grid": len(reg), "reg_share": float(d.reg.mean()),
           "drift5_by_coin": drift}
    def bucket(col, q=3):
        x = reg.dropna(subset=[col]).copy()
        x["b"] = pd.qcut(x[col].rank(method="first"), q, labels=False)
        t = x.groupby("b").agg(n=("ex5", "size"), mean_ex5=("ex5", "mean"),
                               mean_fwd5=("fwd5", "mean"), lo=(col, "min"), hi=(col, "max"))
        top, bot = x[x.b == q-1].ex5, x[x.b == 0].ex5
        t.loc["top-bot_t"] = [np.nan, stats.ttest_ind(top, bot, equal_var=False).statistic, np.nan, np.nan, np.nan]
        return t
    for col in ["rng_sd", "rng_rel60", "ret1_sd", "clv", "ret5_past", "ret20_past", "dist_hi20", "sd_ratio", "fc"]:
        out["q_" + col] = bucket(col)
    out["by_coin"] = reg.groupby("coin").ex5.agg(["size", "mean"])
    out["by_year"] = reg.groupby("year").ex5.agg(["size", "mean"])
    out["by_weekday_1d_all_reg"] = d[d.reg & d.fwd1.notna()].groupby("wd").fwd1.agg(["size", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))])
    # wide days split by up/down close
    x = reg.dropna(subset=["rng_sd", "ret1"]).copy()
    x["wide"] = x.rng_sd > x.rng_sd.median()
    x["up"] = x.ret1 > 0
    out["wide_x_up"] = x.groupby(["wide", "up"]).ex5.agg(["size", "mean"])
    # book
    bk = []
    for coin, wins in data["days"].items():
        for w, dd in wins.items():
            bk.append(dd.assign(coin=coin, win=w))
    bk = pd.concat(bk)
    out["book_daily_by_win"] = bk.groupby("win").book_return.agg(["size", "mean", "sum"])
    return out

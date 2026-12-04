def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]) / b["close"]
            b["r20"] = rng.rolling(20, min_periods=20).mean()
            b["wid3"] = rng.rolling(3).mean() / b["r20"] - 1
            b["day1"] = rng / b["r20"]
            b["body"] = b["close"] / b["open"] - 1
            b["drop_rel"] = -b["body"] / b["r20"]
            b["clv"] = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            b["ret3p"] = b["close"] / b["close"].shift(3) - 1
            b["drop3_rel"] = -b["ret3p"] / b["r20"]
            for h in (1, 2, 3):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["date"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    out = {}
    drift = {}
    for h in (1, 2, 3):
        g = B[(B["pos"] % h == 0)].dropna(subset=[f"f{h}"])
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    cc = B[(B["regime_trend"] == "choppy") & (B["regime_agitation"] == "calm")].dropna(subset=["wid3"])
    def dct(x, dates):
        s = pd.Series(x.values, index=dates.values).groupby(level=0).sum()
        return s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) * (len(s) / len(x)) if len(s) > 2 else np.nan
    res = []
    for h in (1, 2, 3):
        g = cc[(cc["pos"] % h == 0)].dropna(subset=[f"f{h}"]).copy()
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
        for name, sub, var in [("all", g, "drop_rel"), ("all", g, "drop3_rel"), ("all", g, "clv"),
                               ("down", g[g["body"] < 0], "drop_rel"), ("down", g[g["body"] < 0], "clv"),
                               ("wide_half", g[g["day1"] > g["day1"].median()], "drop_rel"),
                               ("narrow_half", g[g["day1"] <= g["day1"].median()], "drop_rel")]:
            sub = sub.dropna(subset=[var])
            if len(sub) < 15: continue
            q = pd.qcut(sub[var], 3, labels=False, duplicates="drop")
            m = sub.groupby(q)["ex"].mean()
            # graded score: ex weighted by centered rank
            r = sub[var].rank(pct=True) - 0.5
            sc = r * sub["ex"]
            s = pd.Series(sc.values, index=sub["date"].values).groupby(level=0).sum()
            tcl = s.mean() / (s.std(ddof=1) / np.sqrt(len(s)))
            res.append({"h": h, "set": name, "var": var, "n": len(sub),
                        "rho": round(stats.spearmanr(sub[var], sub["ex"]).correlation, 3),
                        "lo": round(m.iloc[0]*100, 2), "mid": round(m.iloc[1]*100, 2), "hi": round(m.iloc[-1]*100, 2),
                        "t_hi_lo": round(stats.ttest_ind(sub.loc[q == q.max(), "ex"], sub.loc[q == 0, "ex"], equal_var=False).statistic, 2),
                        "t_rankscore_dayclust": round(tcl, 2)})
    out["drop_table"] = pd.DataFrame(res)
    g = cc[(cc["pos"] % 2 == 0)].dropna(subset=["f2"]).copy()
    g["ex"] = g["f2"] - g["coin"].map(drift[2])
    g["q"] = pd.qcut(g["drop_rel"], 3, labels=["up", "mid", "bigdrop"])
    out["h2_drop_by_coin"] = g.groupby(["coin", "q"])["ex"].agg(["count", "mean"]).round(4)
    out["h2_drop_by_year"] = g.groupby(["year", "q"])["ex"].agg(["count", "mean"]).round(4)
    out["h2_drop_by_win_rho"] = g.groupby("win").apply(lambda s: pd.Series({"n": len(s),
        "rho": stats.spearmanr(s["drop_rel"], s["ex"]).correlation if len(s) > 5 else np.nan})).round(3)
    # 2x2 wide/narrow x down/up
    g["wide"] = np.where(g["day1"] > g["day1"].median(), "wide", "narrow")
    g["dir"] = np.where(g["body"] < 0, "down", "up")
    out["h2_wide_dir"] = g.groupby(["wide", "dir"])["ex"].agg(["count", "mean", "std"]).round(4)
    return out

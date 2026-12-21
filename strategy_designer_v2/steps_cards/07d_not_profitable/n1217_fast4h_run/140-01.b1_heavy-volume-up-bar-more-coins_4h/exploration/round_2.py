def explore(data):
    import numpy as np, pandas as pd
    out = {}
    def key(s):
        s = pd.to_datetime(s, utc=True)
        return s.dt.tz_localize(None).dt.floor("D")
    recs = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w].copy()
            b["dkey"] = key(b["timestamp"])
            last = b.groupby("dkey").last()
            d = d.copy(); d["dkey"] = key(d["day"])
            d = d.sort_values("dkey").reset_index(drop=True)
            d["trend"] = d["dkey"].map(last["regime_trend"]).shift(1)
            d["agit"] = d["dkey"].map(last["regime_agitation"]).shift(1)
            d["pos"] = d["dkey"].map(last["postRebalance_current_allocation"]).shift(1)
            d["inpos"] = d["dkey"].map(b.groupby("dkey")["postRebalance_current_allocation"].apply(lambda x: (x.abs() > 0).any()))
            d["coin"] = coin; d["win"] = w
            recs.append(d)
    D = pd.concat(recs).dropna(subset=["book_return"])
    out["n_days_mapped"] = int(D["trend"].notna().sum())
    agg = dict(n=("book_return", "size"), book_bps=("book_return", lambda x: 1e4*x.mean()),
               coin_bps=("coin_return", lambda x: 1e4*x.mean()), share_inpos=("inpos", "mean"))
    out["book_by_trend"] = D.groupby("trend").agg(**agg).round(2)
    out["book_by_box"] = D.groupby(["trend", "agit"]).agg(**agg).round(2)
    def book_stats(sub):
        p = sub.groupby(["win", "dkey"]).agg(b=("book_return", "mean"), h=("coin_return", "mean")).reset_index()
        p["wn"] = p["win"].str[1:].astype(int)
        p = p.sort_values(["wn", "dkey"])
        r = {}
        for col in ("b", "h"):
            x = p[col]
            sh = x.mean() / x.std() * np.sqrt(365)
            v = (1 + x).cumprod(); dd = (v / v.cummax() - 1).min()
            yr = v.iloc[-1] ** (365 / len(x)) - 1
            r[col + "_sharpe"] = sh; r[col + "_yr_pct"] = 100*yr; r[col + "_dd_pct"] = 100*dd; r[col + "_calmar"] = yr / -dd
        r["days"] = len(p)
        return pd.Series(r)
    out["stats_all"] = book_stats(D).round(3)
    out["stats_rising"] = book_stats(D[D.trend == "rising"]).round(3)
    out["stats_not_falling"] = book_stats(D[D.trend.isin(["rising", "choppy"])]).round(3)
    out["stats_falling"] = book_stats(D[D.trend == "falling"]).round(3)
    # deepest fall and what it held
    p = D.groupby(["win", "dkey"])["book_return"].mean().reset_index()
    p["wn"] = p["win"].str[1:].astype(int); p = p.sort_values(["wn", "dkey"]).reset_index(drop=True)
    v = (1 + p["book_return"]).cumprod(); dd = v / v.cummax() - 1
    tr = dd.idxmin(); pk = v[:tr+1].idxmax()
    keys = set(zip(p.loc[pk:tr, "win"], p.loc[pk:tr, "dkey"]))
    Dd = D[[k in keys for k in zip(D["win"], D["dkey"])]]
    out["dd_windows"] = ",".join(sorted(set(p.loc[pk:tr, "win"])))
    out["in_dd_by_trend"] = Dd.groupby("trend").agg(**agg).round(2)
    # condition-alone check: past 5-day return on light up bars; ratio grading inside rising
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].values; vv = b["volume"].values.astype(float); n = len(c)
            ratio = vv / pd.Series(vv).shift(1).rolling(30).mean().values
            up = np.r_[False, c[1:] > c[:-1]]
            r5 = pd.Series(c).pct_change(30).values
            f6 = np.full(n, np.nan); f6[:n-6] = c[6:] / c[:n-6] - 1
            tr_ = b["regime_trend"].values
            for s in range(0, n - 6, 6):
                for i in range(s, s + 6):
                    if up[i] and not np.isnan(ratio[i]):
                        rows.append((coin, f6[i], ratio[i] >= 2, ratio[i], r5[i], tr_[i]))
                        break
    G = pd.DataFrame(rows, columns=["coin", "f6", "heavy", "ratio", "r5", "trend"])
    G["x6"] = G["f6"] - G.groupby("coin")["f6"].transform("mean")
    G = G.dropna(subset=["x6", "r5"])
    G["r5q"] = pd.qcut(G["r5"], 5, labels=False)
    out["x6_by_r5q_heavy_vs_light_bps"] = (1e4*G.groupby(["r5q", "heavy"])["x6"].mean().unstack()).round(1)
    out["x6_rising_heavy_vs_light_bps"] = (1e4*G.groupby(["trend", "heavy"])["x6"].mean().unstack()).round(1)
    R = G[(G.trend == "rising") & G.heavy].copy()
    R["rq"] = pd.qcut(R["ratio"], 3, labels=False)
    out["rising_heavy_by_ratio_tercile"] = R.groupby("rq").agg(n=("x6", "size"), x6_bps=("x6", lambda x: 1e4*x.mean()), ratio=("ratio", "median")).round(2)
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["coin"] = coin; b["win"] = w
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"].fillna(0)
            b["ret1"] = c.shift(-1) / c - 1
            b["bookr"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b["fwd5"] = c.shift(-5) / c - 1
            hl = (b["high"] - b["low"])
            b["width"] = hl / hl.rolling(20, min_periods=20).mean() - 1
            # max width of last 5 days (signal still alive), days since last wide day
            b["wmax5"] = b["width"].rolling(5, min_periods=1).max()
            b["r5p"] = c / c.shift(5) - 1
            b["r20"] = c / c.shift(20) - 1
            b["dd20"] = c / c.rolling(20, min_periods=20).max() - 1
            b["pos"] = np.arange(len(b))
            b["grid"] = b["pos"] % 5 == 0
            b["fcst"] = b["forecast"]
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = B[B["grid"]].groupby("coin")["fwd5"].mean()
    B["ex5"] = B["fwd5"] - B["coin"].map(drift)
    B["ex1"] = B["ret1"] - B["coin"].map(B.groupby("coin")["ret1"].mean())
    R = B[B["inreg"]].dropna(subset=["bookr"]).copy()
    # book daily contribution by whether position came from a recent wide day
    R["recentwide"] = R["wmax5"] > 0.3
    R["inpos"] = R["alloc"] > 0
    out["regime days by position x recent wide"] = R.groupby(["inpos", "recentwide"]).agg(n=("bookr", "size"), book_bps=("bookr", lambda x: x.mean()*1e4), coin_bps=("ret1", lambda x: x.mean()*1e4), ex1_bps=("ex1", lambda x: x.mean()*1e4), alloc=("alloc", "mean"))
    # same split in w18 only
    R18 = R[R["win"] == "w18"]
    out["w18 by position x recent wide"] = R18.groupby(["inpos", "recentwide"]).agg(n=("bookr", "size"), book_bps=("bookr", lambda x: x.mean()*1e4), coin_bps=("ret1", lambda x: x.mean()*1e4))
    out["w18 by coin"] = R18.groupby("coin").agg(n=("bookr", "size"), inpos=("inpos", "mean"), book_bps=("bookr", lambda x: x.mean()*1e4), coin_bps=("ret1", lambda x: x.mean()*1e4), r20=("r20", "mean"), width=("width", "mean"))
    # alternative books on regime days: long only while recent wide (wmax over k days), size by width
    def daily(sub, col):
        d = sub.groupby(["win", "timestamp"])[col].mean().reset_index().sort_values("timestamp")
        v = (1 + d[col]).cumprod(); dd = (v / v.cummax() - 1).min()
        yrs = len(d) / 365
        cagr = v.iloc[-1] ** (1 / yrs) - 1
        return pd.Series({"days": len(d), "mean_bps": d[col].mean()*1e4, "sharpe": d[col].mean()/d[col].std()*np.sqrt(365), "maxDD%": dd*100, "yearly%": cagr*100, "calmar": cagr/abs(dd) if dd < 0 else np.nan})
    alts = {}
    R["hold"] = R["ret1"]
    alts["holding"] = daily(R, "hold")
    alts["actual book"] = daily(R, "bookr")
    for k, th in [(1, 0.0), (3, 0.3), (5, 0.3), (5, 0.6), (3, 0.6)]:
        col = f"alt_{k}_{th}"
        wm = R["width"] if k == 1 else R.groupby(["coin", "win"])["width"].transform(lambda s: s.rolling(k, min_periods=1).max())
        R[col] = np.where(wm > th, 1.0, 0.0) * R["ret1"]
        alts[col] = daily(R, col)
    # exclude when the coin is in the lower part of its 20-day range (dd20 deep) -- condition from falls
    R["alt_wide5_notdeep"] = np.where((R["wmax5"] > 0.3) & (R["dd20"] > -0.10), 1.0, 0.0) * R["ret1"]
    alts["wide5 & dd20>-10%"] = daily(R, "alt_wide5_notdeep")
    out["alternative books (unit long, no cost)"] = pd.DataFrame(alts).T
    # trades per day of alt k=5 th .3
    # condition-alone check: dd20 > -10% on grid
    G = B[B["inreg"] & B["grid"]].dropna(subset=["ex5", "width", "dd20"])
    G["wide"] = G["width"] > 0.3
    G["shallow"] = G["dd20"] > -0.10
    out["grid wide x shallow dd20"] = G.groupby(["wide", "shallow"]).agg(n=("ex5", "size"), ex5=("ex5", lambda x: x.mean()*100), t=("ex5", lambda x: stats.ttest_1samp(x, 0).statistic))
    # graded: ex5 by width on all regime bars (overlapping, only info) day-clustered-ish slopes by window half
    G["pre2020"] = G["timestamp"].astype(str).str[:4].astype(int) < 2020
    out["grid wide by period"] = G.groupby(["pre2020", "wide"]).agg(n=("ex5", "size"), ex5=("ex5", lambda x: x.mean()*100))
    # how often the actual book holds after narrow days
    out["alloc by last width bucket"] = R.groupby(pd.cut(R["width"], [-1, -0.3, 0, 0.3, 0.8, 10])).agg(n=("alloc", "size"), inpos=("inpos", "mean"), alloc=("alloc", "mean"), coin_next_bps=("ret1", lambda x: x.mean()*1e4))
    return out

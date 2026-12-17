def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r24 = c / c.shift(24) - 1
            vsum = v.rolling(24).sum()
            top2 = v.rolling(24).apply(lambda x: np.sort(x)[-2:].sum(), raw=True)
            share = top2 / vsum
            relvol = vsum / vsum.rolling(720, min_periods=240).mean()
            ts = pd.to_datetime(b["timestamp"])
            for h in (6, 12, 24, 48):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                rows.append(pd.DataFrame({"coin": coin, "win": w, "h": h,
                    "r24": r24.iloc[idx].values, "share": share.iloc[idx].values,
                    "relvol": relvol.iloc[idx].values, "fwd": fwd.iloc[idx].values,
                    "day": ts.iloc[idx].dt.floor("D").values, "year": ts.iloc[idx].dt.year.values,
                    "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values}))
    df = pd.concat(rows).dropna(subset=["r24", "share", "fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["cont"] = np.sign(df["r24"]) * df["ex"]   # excess in the direction of the day's move
    df["side"] = np.where(df["r24"] < 0, "fall", "rise")

    def pooled(g, col="cont"):
        s = g.groupby("day")[col].sum(); n = len(s)
        t = s.mean() / (s.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"n": len(g), "days": n, "mean%": 100 * g[col].mean(), "t": t})

    # per coin: rank of |r24| within coin (size of move vs coin's usual), share tercile within coin
    df["absq"] = df.groupby(["coin", "h"])["r24"].transform(lambda x: pd.qcut(x.abs().rank(method="first"), 3, labels=False))
    df["shq"] = df.groupby(["coin", "h"])["share"].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=False))
    big = df[df.absq == 2]
    out["bigmove_cont_by_h_side_share"] = big.groupby(["h", "side", "shq"]).apply(pooled).round(3)
    # hi minus lo share continuation, big moves, Welch t
    from scipy import stats
    dd = {}
    for (h, side), g in big.groupby(["h", "side"]):
        a = g[g.shq == 2]["cont"]; bb = g[g.shq == 0]["cont"]
        dd[(h, side)] = pd.Series({"hi-lo%": 100 * (a.mean() - bb.mean()), "welch_t": stats.ttest_ind(a, bb, equal_var=False).statistic})
    out["bigmove_hi_minus_lo_share"] = pd.DataFrame(dd).T.round(3)
    # robust: ranked regression of cont on share rank, within big moves, by h
    big12 = big[big.h == 12]
    out["h12_big_hishare_by_coin"] = big12[big12.shq == 2].groupby("coin").apply(pooled).round(3)
    out["h12_big_hishare_by_year"] = big12[big12.shq == 2].groupby("year").apply(pooled).round(3)
    out["h12_big_hishare_by_trend_side"] = big12[big12.shq == 2].groupby(["trend", "side"]).apply(pooled).round(3)
    out["h12_big_hishare_by_agit_side"] = big12[big12.shq == 2].groupby(["agit", "side"]).apply(pooled).round(3)
    out["h24_big_hishare_by_coin"] = big[(big.h == 24) & (big.shq == 2)].groupby("coin").apply(pooled).round(3)
    # windows: early vs late halves
    big12 = big12.assign(wn=big12.win.str[1:].astype(int))
    big12["wgrp"] = pd.cut(big12.wn, [0, 9, 13, 16, 18], labels=["w1-9", "w10-13", "w14-16", "w17-18"])
    out["h12_big_hishare_by_wgrp"] = big12[big12.shq == 2].groupby("wgrp", observed=True).apply(pooled).round(3)
    out["h12_big_loshare_by_wgrp"] = big12[big12.shq == 0].groupby("wgrp", observed=True).apply(pooled).round(3)
    return out

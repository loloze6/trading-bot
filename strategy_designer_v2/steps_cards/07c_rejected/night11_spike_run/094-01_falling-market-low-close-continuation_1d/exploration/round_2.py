def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]; trades = data["trades"]
    out = {}
    # coin normal drift per h from non-overlapping grid
    drift = {}
    recs = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; hi = df["high"].values; lo = df["low"].values
            rng = hi - lo
            loc = np.where(rng > 0, (hi - c) / np.where(rng > 0, rng, 1), np.nan)
            ret1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            r60 = pd.Series(c).pct_change(60).values * 100
            reg = df["regime"].values
            falling = np.where(np.isnan(r60), reg != "chop", r60 < -10)
            ret20 = pd.Series(c).pct_change(20).values
            fc = df["forecast"].values
            alloc = df["postRebalance_current_allocation"].values
            prev = df["previous_allocation"].values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            n = len(df)
            for h in [1, 2, 3, 5, 10]:
                g = [c[i + h] / c[i] - 1 for i in range(0, n - h, h)]
                drift.setdefault((coin, h), []).extend(g)
            for i in range(n):
                recs.append(dict(coin=coin, win=w, i=i, n=n, ts=df["timestamp"].iloc[i], loc=loc[i],
                                 ret1=ret1[i], falling=falling[i], ret20=ret20[i], year=yr[i],
                                 newshort=(alloc[i] < 0) and not (prev[i] < 0),
                                 **{f"f{h}": (c[i + h] / c[i] - 1) if i + h < n else np.nan for h in [1, 2, 3, 5, 10]}))
    R = pd.DataFrame(recs)
    for h in [1, 2, 3, 5, 10]:
        d = {k[0]: np.mean(v) for k, v in drift.items() if k[1] == h}
        R[f"u{h}"] = R[f"f{h}"] - R["coin"].map(d)

    def events(mask, h):
        # non-overlapping events per coin-window: after an event skip h bars
        sel = []
        for (coin, w), g in R[mask].groupby(["coin", "win"]):
            last = -10**9
            for idx, i in zip(g.index, g["i"].values):
                if i >= last + h:
                    sel.append(idx); last = i
        return R.loc[sel]

    def summ(E, h):
        x = E[f"u{h}"].dropna()
        d = E.dropna(subset=[f"u{h}"]).groupby("ts")[f"u{h}"].sum()
        t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
        return pd.Series({"n": len(x), "days": len(d), "mean_unus_long": x.mean(),
                          "mean_total": E[f"f{h}"].mean(), "t_day": t, "share_down": (E[f"f{h}"] < 0).mean()})

    base = R.falling & (R.ret1 < 0) & (R["loc"] >= 0.5)
    tab = {}
    for h in [1, 2, 3, 5, 10]:
        tab[f"h{h}"] = summ(events(base, h), h)
    out["events falling downday loc>=.5 by h"] = pd.DataFrame(tab).T.round(4)
    tab = {}
    for h in [1, 3, 5, 10]:
        tab[f"h{h}"] = summ(events(R.newshort, h), h)
    out["strategy new short entries by h"] = pd.DataFrame(tab).T.round(4)
    E3 = events(base, 3).copy()
    E3["locbin"] = pd.cut(E3["loc"], [0.49, 0.625, 0.75, 0.875, 1.01], labels=[".5-.62", ".62-.75", ".75-.87", ".87-1"])
    out["events h3 by loc"] = E3.groupby("locbin").apply(lambda g: summ(g, 3)).round(4)
    E10 = events(base, 10).copy()
    E10["locbin"] = pd.cut(E10["loc"], [0.49, 0.625, 0.75, 0.875, 1.01], labels=[".5-.62", ".62-.75", ".75-.87", ".87-1"])
    out["events h10 by loc"] = E10.groupby("locbin").apply(lambda g: summ(g, 10)).round(4)
    E3["r20q"] = pd.qcut(E3["ret20"], 3, labels=["fell20_most", "mid", "fell20_least"])
    out["events h3 by 20d ret"] = E3.groupby("r20q").apply(lambda g: summ(g, 3)).round(4)
    out["events h3 by coin"] = E3.groupby("coin").apply(lambda g: summ(g, 3)).round(4)
    out["events h3 by year"] = E3.groupby("year").apply(lambda g: summ(g, 3)).round(4)
    nf = (~R.falling) & (R.ret1 < 0) & (R["loc"] >= 0.5)
    out["events NOT falling downday loc>=.5 h3"] = summ(events(nf, 3), 3).round(4)
    hi_ = R.falling & (R.ret1 < 0) & (R["loc"] < 0.5)
    out["events falling downday loc<.5 h3"] = summ(events(hi_, 3), 3).round(4)
    return out

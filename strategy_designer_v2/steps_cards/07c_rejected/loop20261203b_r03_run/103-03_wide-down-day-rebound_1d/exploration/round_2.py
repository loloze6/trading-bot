def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [2, 3, 5]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = b["high"] - b["low"]
            ratio = rng / rng.shift(1).rolling(20).mean()
            body = (b["close"] - b["open"]) / b["open"]
            loc = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            fc = b["forecast"]
            for h in H:
                fwd = b["close"].shift(-h) / b["close"] - 1
                for i in np.arange(0, len(b), h):
                    if pd.isna(fwd.iloc[i]) or pd.isna(ratio.iloc[i]) or not ra.iloc[i]:
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, ratio=ratio.iloc[i], down=body.iloc[i] < 0,
                                     loc=loc.iloc[i], fc=fc.iloc[i], ts=b["timestamp"].iloc[i],
                                     ex=fwd.iloc[i] - drift[(coin, h)], tot=fwd.iloc[i]))
    df = pd.DataFrame(rows)
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g.ex.mean(), mean_tot=g.tot.mean(),
                              t=stats.ttest_1samp(g.ex, 0).statistic if len(g) > 2 else np.nan))
    out = {}
    df["rt"] = df.groupby("h")["ratio"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["h x down x ratio tercile"] = df.groupby(["h", "down", "rt"]).apply(summ)
    out["spearman ratio vs ex by h x down"] = df.groupby(["h", "down"]).apply(
        lambda g: pd.Series(stats.spearmanr(g.ratio, g.ex), index=["rho", "p"]))
    d3 = df[(df.h == 3)].copy()
    d3["lt"] = pd.qcut(d3["loc"], 3, labels=False, duplicates="drop")
    out["h3 wide tercile by close loc tercile"] = d3[d3.rt == 2].groupby("lt").apply(summ)
    out["h3 wide tercile by window"] = d3[d3.rt == 2].groupby("win").apply(summ)
    out["h3 wide tercile by coin"] = d3[d3.rt == 2].groupby("coin").apply(summ)
    out["h3 wide tercile by year"] = d3[d3.rt == 2].assign(y=pd.to_datetime(d3.ts).dt.year).groupby("y").apply(summ)
    d5 = df[(df.h == 5) & df.down]
    out["h5 down by forecast>0"] = d5.groupby(d5.fc > 0).apply(summ)
    return out

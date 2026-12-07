def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            rng = (df["high"] - df["low"]) / df["close"]
            mult = (df["high"] - df["low"]) / (df["high"] - df["low"]).rolling(20, min_periods=20).mean() - 1
            c = df["close"].values
            up = df["close"] > df["open"]
            upprev = df["close"].diff() > 0
            pos_in_range = (df["close"] - df["low"]) / (df["high"] - df["low"])
            ret5 = df["close"].pct_change(5)
            inreg = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            for h in H:
                for i in range(0, len(df) - h, h):
                    if not inreg.iloc[i] or np.isnan(mult.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, mult=mult.iloc[i],
                                     ex=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     tot=c[i + h] / c[i] - 1,
                                     upprev=bool(upprev.iloc[i]), pir=pos_in_range.iloc[i],
                                     ret5=ret5.iloc[i], year=df["timestamp"].iloc[i].year if hasattr(df["timestamp"].iloc[i], "year") else pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    out = {}
    # slope t by horizon, all and wide only
    hs = []
    for h in H:
        x = d[d.h == h]
        s = stats.linregress(x["mult"].clip(lower=0), x["ex"])
        s2 = stats.linregress(x["mult"], x["ex"])
        w = x[x.mult > 0]
        n = x[x.mult <= 0]
        hs.append(dict(h=h, n=len(x), t_clip=s.slope / s.stderr, t_raw=s2.slope / s2.stderr,
                       wide_mean=w.ex.mean(), narrow_mean=n.ex.mean(),
                       t_wide_vs_narrow=stats.ttest_ind(w.ex, n.ex, equal_var=False).statistic,
                       n_wide=len(w)))
    out["by horizon"] = pd.DataFrame(hs)
    x = d[d.h == 3].copy()
    x["q"] = pd.qcut(x["mult"], 5, labels=False)
    out["h3 by mult quintile"] = x.groupby("q").agg(n=("ex", "size"), mult=("mult", "mean"), ex=("ex", "mean"), tot=("tot", "mean"))
    x["dir"] = np.where(x.upprev, "up", "down")
    x["wide"] = x.mult > 0
    out["h3 wide x dir"] = x.groupby(["wide", "dir"]).agg(n=("ex", "size"), ex=("ex", "mean"), sd=("ex", "std"))
    x["pirb"] = pd.cut(x.pir, [-0.01, 1/3, 2/3, 1.01], labels=["low", "mid", "high"])
    out["h3 wide by close in range"] = x[x.wide].groupby("pirb").agg(n=("ex", "size"), ex=("ex", "mean"))
    out["h3 by coin"] = x.groupby("coin").apply(lambda g: pd.Series(dict(n=len(g), nwide=(g.mult > 0).sum(), ex_wide=g[g.mult > 0].ex.mean(), ex_narrow=g[g.mult <= 0].ex.mean(), t=(lambda s: s.slope / s.stderr)(stats.linregress(g.mult.clip(lower=0), g.ex)) if len(g) > 10 else np.nan)))
    out["h3 by year"] = x.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), nwide=(g.mult > 0).sum(), ex_wide=g[g.mult > 0].ex.mean(), ex_narrow=g[g.mult <= 0].ex.mean())))
    x["r5b"] = pd.qcut(x.ret5, 3, labels=["fell", "flat", "rose"])
    out["h3 wide by prior 5d return"] = x[x.wide].groupby("r5b").agg(n=("ex", "size"), ex=("ex", "mean"))
    return out

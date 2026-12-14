def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    drift = {}
    usual = {}
    for h in [3, 7, 14]:
        for coin, ws in bars.items():
            rets = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rets.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rets) if rets else np.nan
            usual[(coin, h)] = np.std(rets, ddof=1) if len(rets) > 1 else np.nan
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(c)
            r30 = pd.Series(c).pct_change(30).values
            tr = df["regime_trend"].values
            ag = df["regime_agitation"].values
            fc = df["forecast"].values
            ts = pd.to_datetime(df["timestamp"])
            for h in [3, 7, 14]:
                for i in range(0, n - h, h):
                    if tr[i] != "choppy" or ag[i] != "agitated" or np.isnan(r30[i]):
                        continue
                    fwd = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, win=w, h=h, r30=r30[i], fc=fc[i],
                                     ex_short=-(fwd - drift[(coin, h)]),
                                     tot_short=-fwd,
                                     strength=-(fwd - drift[(coin, h)]) / usual[(coin, h)],
                                     day=ts[i].normalize(), year=ts[i].year))
    d = pd.DataFrame(rows)

    def summ(g):
        x = g["ex_short"]
        daysum = g.groupby("day")["ex_short"].apply(lambda s: (s - x.mean()).sum())
        G = len(daysum)
        se = np.sqrt((daysum ** 2).sum() * G / max(G - 1, 1)) / len(x) if G > 1 else np.nan
        return pd.Series(dict(n=len(x), days=G, mean_ex_short=x.mean(), t=x.mean() / se if se else np.nan,
                              mean_tot_short=g["tot_short"].mean(), strength=g["strength"].mean()))

    d["side"] = np.where(d["r30"] < 0, "month down", "month up")
    out["by horizon and month side"] = d.groupby(["h", "side"]).apply(summ)
    d7 = d[d.h == 7].copy()
    for side in ["month down", "month up"]:
        s = d7[d7.side == side].copy()
        s["q"] = pd.qcut(s["r30"].abs(), 3, labels=["small", "mid", "large"])
        out[f"h7 {side} by |r30| tercile"] = s.groupby("q").apply(summ)
        out[f"h7 {side} corr |r30| vs ex_short"] = float(stats.spearmanr(s["r30"].abs(), s["ex_short"]).correlation)
    dn = d7[d7.side == "month down"]
    out["h7 down by coin"] = dn.groupby("coin").apply(summ)
    out["h7 down by year"] = dn.groupby("year").apply(summ)
    out["h7 down by window"] = dn.groupby("win").apply(summ)
    d14 = d[(d.h == 14) & (d.side == "month down")].copy()
    d14["q"] = pd.qcut(d14["r30"].abs(), 3, labels=["small", "mid", "large"])
    out["h14 down by tercile"] = d14.groupby("q").apply(summ)
    return out

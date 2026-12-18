def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            oc = np.column_stack([df[f"other_close_{k}"].astype(float).values for k in range(1, 12)])
            n = len(df)
            fc = df["forecast"].astype(float).values
            tr = df["regime_trend"].values
            ag = df["regime_agitation"].values
            ts = pd.to_datetime(df["timestamp"]).values
            for L in (3, 7, 14):
                for h in (3, 7, 14):
                    for t in range(0, n, h):
                        if t + h >= n or t - L < 0:
                            continue
                        if tr[t] != "choppy":
                            continue
                        with np.errstate(all="ignore"):
                            og = np.log(oc[t] / oc[t - L])
                            gap = np.log(c[t] / c[t - L]) - np.nanmean(og)
                            ofw = oc[t + h] / oc[t] - 1
                            rel = (c[t + h] / c[t] - 1) - np.nanmean(ofw)
                            mkt_past = np.nanmean(og)
                        if not np.isfinite(gap) or not np.isfinite(rel):
                            continue
                        rows.append(dict(coin=coin, w=w, L=L, h=h, day=ts[t], gap=gap, rel=rel,
                                         fc=fc[t], ag=ag[t], mkt=mkt_past, year=pd.Timestamp(ts[t]).year))
    d = pd.DataFrame(rows)

    def ct(x, days):
        x = pd.Series(np.asarray(x, float)); g = pd.Series(np.asarray(days))
        m = x.mean(); s = (x - m).groupby(g.values).sum()
        G = len(s)
        se = np.sqrt((s**2).sum() * G / max(G - 1, 1)) / len(x)
        return m, m / se if se > 0 else np.nan, len(x), G

    out = {}
    # fade measure: -sign(gap)*rel normalized via z of gap? use -gap*rel scaled; report fade = -sign(gap)*rel
    res = []
    for (L, h), g in d.groupby(["L", "h"]):
        f = -np.sign(g["gap"]) * g["rel"]
        m, t, n, G = ct(f, g["day"])
        b = np.polyfit(g["gap"], g["rel"], 1)[0]
        res.append(dict(L=L, h=h, fade_mean=m, t=t, n=n, days=G, slope=b))
    out["fade by lookback/horizon (sign)"] = pd.DataFrame(res)

    g7 = d[(d.L == 7) & (d.h == 7)].copy()
    g7["fade"] = -np.sign(g7["gap"]) * g7["rel"]
    def tab(key):
        r = []
        for k, g in g7.groupby(key):
            m, t, n, G = ct(g["fade"], g["day"]); r.append(dict(key=k, mean=m, t=t, n=n, days=G))
        return pd.DataFrame(r)
    g7["side"] = np.where(g7["gap"] > 0, "leader", "laggard")
    g7["absq"] = pd.qcut(g7["gap"].abs(), 4, labels=["q1", "q2", "q3", "q4"])
    g7["mktside"] = np.where(g7["mkt"] > 0, "mkt up", "mkt down")
    out["by agitation"] = tab("ag")
    out["by side"] = tab("side")
    out["by gap size quartile"] = tab("absq")
    out["by coin"] = tab("coin")
    out["by window"] = tab("w")
    out["by market past move"] = tab("mktside")
    g7["side_ag"] = g7["side"] + "_" + g7["ag"].astype(str)
    out["side x agitation"] = tab("side_ag")
    # replicate main measure with forecast
    gm = g7[g7.fc != 0]
    m, t, n, G = ct(gm["fc"] / 10 * gm["rel"], gm["day"])
    out["main replica"] = pd.Series(dict(mean=m, t=t, n=n, days=G))
    return out

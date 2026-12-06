def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [1, 2, 3, 5]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs)
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            rng = (b["high"] - b["low"]).rolling(20, min_periods=10).mean()
            sh = (np.minimum(b["open"], b["close"]) - b["low"]) / rng
            body = (b["close"] - b["open"]) / rng
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            cl = b["close"].values
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for off in range(h):
                    for i in range(off, len(b) - h, h):
                        if not reg.iloc[i] or np.isnan(sh.iloc[i]):
                            continue
                        r = cl[i + h] / cl[i] - 1
                        rows.append(dict(coin=c, win=w, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                         h=h, off=off, sh=sh.iloc[i], body=body.iloc[i],
                                         ex=r - drift[(c, h)]))
    df = pd.DataFrame(rows)
    df["q"] = df.groupby(["h", "off"])["sh"].transform(lambda s: pd.qcut(s.rank(method="first"), 5, labels=False))

    def mt(d):
        g = d.groupby("day")["ex"].sum()
        n = len(d)
        m = d["ex"].mean()
        se = np.sqrt((g - g.mean() * 0).pow(2).sum()) / n if n > 1 else np.nan
        return pd.Series(dict(n=n, mean_ex=m, t=m / se if se else np.nan))

    out = {}
    out["quintile_by_h_off0"] = df[df.off == 0].groupby(["h", "q"]).apply(mt)
    d3 = df[df.h == 3]
    out["h3_top_vs_rest_by_offset"] = d3.groupby(["off", d3.q == 4]).apply(mt)
    top = d3[d3.q == 4]
    out["h3_top_by_coin_alloffsets"] = top.groupby("coin").apply(mt)
    out["h3_top_by_year_alloffsets"] = top.groupby("year").apply(mt)
    out["h3_top_by_closeside"] = top.groupby(top.body > 0).apply(mt)
    out["h3_q0to3_mean"] = d3[d3.q < 4].groupby("off").apply(mt)
    return out

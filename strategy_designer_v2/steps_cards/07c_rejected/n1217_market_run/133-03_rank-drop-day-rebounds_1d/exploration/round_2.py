def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    out = {}
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            r = df["coin_rank"].values.astype(float) - 0.5
            dr = np.r_[np.nan, np.diff(r)]
            c1 = df["close"].pct_change().values
            vol = df["close"].pct_change().rolling(30, min_periods=20).std().values
            year = pd.to_datetime(df["timestamp"]).dt.year.values
            for h in (1, 3, 5, 10):
                for i in range(0, len(df) - h, h):
                    rows.append((coin, w, h, r[i], dr[i], c1[i], vol[i], c[i + h] / c[i] - 1,
                                 df["regime_trend"].iat[i], df["regime_agitation"].iat[i], year[i],
                                 pd.Timestamp(df["timestamp"].iat[i]).normalize()))
    d = pd.DataFrame(rows, columns=["coin", "w", "h", "rank", "drank", "r1", "vol", "fwd", "trend", "agit", "year", "day"])
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d = d.dropna(subset=["rank"])

    def tday(g):
        g = g.dropna(subset=["ex"])
        s = g.groupby("day")["ex"].sum(); k = g.groupby("day").size()
        n = len(g); m = g["ex"].mean()
        se = np.sqrt(((s - k * m) ** 2).sum()) / n if n > 1 else np.nan
        return pd.Series({"n": n, "days": s.size, "mean_ex_%": 100 * m, "t": m / se if se else np.nan})

    d["bucket"] = pd.cut(d["rank"], [-0.51, -0.4, -0.25, -0.1, 0, 0.1, 0.25, 0.4, 0.51])
    out["by rank bucket x h"] = d.groupby(["bucket", "h"], observed=True).apply(tday)["mean_ex_%"].unstack(1).round(2)
    out["t by rank bucket x h"] = d.groupby(["bucket", "h"], observed=True).apply(tday)["t"].unstack(1).round(2)
    d["dbucket"] = pd.cut(d["drank"], [-1.01, -0.5, -0.25, 0, 0.25, 0.5, 1.01])
    out["t by place-change bucket x h"] = d.groupby(["dbucket", "h"], observed=True).apply(tday)[["mean_ex_%", "t"]].unstack(1).round(2)
    d["z"] = d["r1"] / d["vol"]
    d["zb"] = pd.cut(d["z"], [-50, -2, -1, 0, 1, 2, 50])
    out["t by own-move z x h"] = d.groupby(["zb", "h"], observed=True).apply(tday)[["mean_ex_%", "t"]].unstack(1).round(2)
    low = d[d["rank"] < -0.25]
    high = d[d["rank"] > 0.25]
    out["bottom quarter by trend x h"] = low.groupby(["trend", "h"]).apply(tday)[["n", "mean_ex_%", "t"]].unstack(1).round(2)
    out["bottom quarter by agit x h"] = low.groupby(["agit", "h"]).apply(tday)[["n", "mean_ex_%", "t"]].unstack(1).round(2)
    out["top quarter by trend x h"] = high.groupby(["trend", "h"]).apply(tday)[["n", "mean_ex_%", "t"]].unstack(1).round(2)
    out["top quarter by agit x h"] = high.groupby(["agit", "h"]).apply(tday)[["n", "mean_ex_%", "t"]].unstack(1).round(2)
    l3 = d[(d.h == 3) & (d["rank"] < 0)]
    out["h3 rank<0 by year"] = l3.groupby("year").apply(tday).round(2)
    out["h3 rank<0 by coin"] = l3.groupby("coin").apply(tday).round(2)
    reg = []
    for h in (1, 3, 5, 10):
        g = d[d.h == h].dropna(subset=["z", "ex"])
        X = np.column_stack([np.ones(len(g)), g["rank"], g["z"]])
        b, *_ = np.linalg.lstsq(X, g["ex"].values, rcond=None)
        res = g["ex"].values - X @ b
        s2 = res @ res / (len(g) - 3)
        se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
        reg.append({"h": h, "n": len(g), "b_rank": b[1], "t_rank": b[1] / se[1], "b_z": b[2], "t_z": b[2] / se[2]})
    out["ols ex ~ rank + own z"] = pd.DataFrame(reg)
    return out

def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        # coin drift per horizon over all windows (non-overlapping)
        drift = {}
        for h in (1, 3, 5):
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; v = b["volume"]
            r = c.pct_change()
            sd = r.rolling(20).std()
            f = pd.DataFrame({
                "ts": pd.to_datetime(b["timestamp"]),
                "pos": np.arange(len(b)),
                "inreg": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "r1z": r / sd,
                "r5z": (c / c.shift(5) - 1) / (sd * np.sqrt(5)),
                "r20z": (c / c.shift(20) - 1) / (sd * np.sqrt(20)),
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "depth": (c / hi.rolling(20).max() - 1) / sd,
                "rangez": ((hi - lo) / c) / sd,
                "volr": v / v.rolling(20).mean(),
                "sdlvl": sd / r.rolling(60).std(),
            })
            for h in (1, 3, 5):
                fr = c.shift(-h) / c - 1
                f[f"y{h}"] = fr - drift[h]
                f[f"t{h}"] = fr
                f[f"g{h}"] = (f["pos"] % h == 0)
            f["coin"] = coin; f["win"] = w
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    d = d[d["inreg"]]
    out = {"regime coin-days": int(len(d))}
    feats = ["r1z", "r5z", "r20z", "clv", "depth", "rangez", "volr", "sdlvl"]
    summ = []
    for h in (1, 3, 5):
        s = d[d[f"g{h}"]].copy()
        s["day"] = s["ts"].dt.floor("D")
        for ft in feats:
            q = s[[ft, f"y{h}", "day"]].dropna()
            if len(q) < 50: continue
            x = q[ft].values; y = q[f"y{h}"].values
            xc = x - x.mean()
            b1 = (xc * (y - y.mean())).sum() / (xc ** 2).sum()
            e = y - y.mean() - b1 * xc
            g = pd.Series(xc * e).groupby(q["day"].values).sum()
            se = np.sqrt((g ** 2).sum()) / (xc ** 2).sum()
            qs = pd.qcut(q[ft], 5, labels=False, duplicates="drop")
            m = q.groupby(qs)[f"y{h}"].mean() * 100
            summ.append({"h": h, "feat": ft, "n": len(q), "days": q["day"].nunique(),
                         "slope_t": b1 / se,
                         **{f"q{int(k)+1}%": m.get(k, np.nan) for k in range(5)}})
    out["feature slopes (excess ret %, quintiles)"] = pd.DataFrame(summ).round(3)
    # weekday, year
    s1 = d[d["g1"]].copy()
    out["weekday next-day excess %"] = s1.groupby(s1["ts"].dt.dayofweek)["y1"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100).round(3)
    s5 = d[d["g5"]].copy()
    out["year 5d excess %"] = s5.groupby(s5["ts"].dt.year)["y5"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100).round(3)
    out["coin 5d excess %"] = s5.groupby("coin")["y5"].agg(["mean", "count"]).assign(mean=lambda x: x["mean"] * 100).round(3)
    return out
